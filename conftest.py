import json
import logging

import allure
import pytest


def pytest_addoption(parser):
    parser.addoption("--env", default="dev", choices=("dev", "staging", "prod"))
    parser.addoption("--base-url", default="https://qa-guru.github.io/one-page-form")
    parser.addoption("--browser", default="chrome", choices=("chrome", "firefox"))
    parser.addoption("--headless", action="store_true", help="Запуск браузера без окна")
    parser.addoption("--wait-timeout", type=float, default=10, help="Явное ожидание в секундах")


@pytest.fixture(scope="session")
def env(pytestconfig):
    return pytestconfig.getoption("--env")


@pytest.fixture(scope="session")
def base_url(pytestconfig):
    return pytestconfig.getoption("--base-url").rstrip("/")


@pytest.fixture(scope="session")
def wait_timeout(pytestconfig):
    timeout = pytestconfig.getoption("--wait-timeout")
    if timeout <= 0:
        raise pytest.UsageError("--wait-timeout должен быть больше нуля")
    return timeout


@pytest.fixture
def driver(pytestconfig):
    from selenium import webdriver

    browser_name = pytestconfig.getoption("--browser")
    headless = pytestconfig.getoption("--headless")
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)

    try:
        browser.set_window_size(1920, 1080)
        allure.dynamic.parameter("browser", browser_name)
        yield browser
    finally:
        browser.quit()


def attach_browser_evidence(browser):
    attachments = [
        ("Скриншот", browser.get_screenshot_as_png, allure.attachment_type.PNG),
        ("HTML страницы", lambda: browser.page_source, allure.attachment_type.HTML),
        ("URL страницы", lambda: browser.current_url, allure.attachment_type.TEXT),
        ("Логи браузера", lambda: json.dumps(browser.get_log("browser"), ensure_ascii=False, indent=2),
         allure.attachment_type.JSON),
    ]
    for name, get_content, attachment_type in attachments:
        try:
            allure.attach(get_content(), name=name, attachment_type=attachment_type)
        except Exception as error:
            logging.getLogger(__name__).warning("Не удалось приложить %s: %s", name, error)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in ("setup", "call"):
        browser = item.funcargs.get("driver")
        if browser is None and item.instance is not None:
            browser = getattr(item.instance, "driver", None)
        if browser is not None:
            attach_browser_evidence(browser)
