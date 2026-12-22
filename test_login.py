import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from generators.login_form_fields_g import g_get_valid_params, g_get_invalid_params
from helpers.login_form_h import get_result_message

LOGIN_INPUT = (By.ID, "login-input")
PASSWORD_INPUT = (By.ID, "password-input")
LOGIN_BUTTON = (By.ID, "submit-button")
LOGIN_FORM = (By.ID, "login-form")
STATUS_MESSAGE = (By.ID, "error-message")
WELCOME_MESSAGE = (By.ID, "welcome-message")
SUCCESS_PANEL = (By.ID, "success-panel")

pytestmark = pytest.mark.selenium


@allure.step("Открыть форму и выполнить авторизацию")
def field_fills(driver, login, password, base_url, wait_timeout):
    # 1. Открытие тестируемой страницы
    driver.get(f"{base_url}/login.html")
    WebDriverWait(driver, wait_timeout).until(EC.visibility_of_element_located(LOGIN_INPUT))

    # 2. Поиск элементов формы
    login_field = driver.find_element(*LOGIN_INPUT)
    password_field = driver.find_element(*PASSWORD_INPUT)
    submit_button = driver.find_element(*LOGIN_BUTTON)

    # 3. Очистка полей и ввод тестовых данных
    with allure.step("Заполнить учебный логин и пароль"):
        login_field.clear()
        login_field.send_keys(login)
        password_field.clear()
        password_field.send_keys(password)

    with allure.step("Отправить форму"):
        submit_button.click()
    return get_result_message(driver, STATUS_MESSAGE, WELCOME_MESSAGE, wait_timeout)


@pytest.mark.parametrize("login, password, expected_text", g_get_valid_params())
@pytest.mark.positive
@pytest.mark.smoke
@allure.feature("Авторизация")
@allure.title("Успешная авторизация: {login}")
@allure.severity(allure.severity_level.CRITICAL)
def test_positive_login(driver, base_url, wait_timeout, login, password, expected_text):
    actual_result = field_fills(driver, login, password, base_url, wait_timeout)

    with allure.step("Проверить успешную авторизацию"):
        assert actual_result == expected_text, f"Ожидался успешный вход, но получено: '{actual_result}'"
        assert driver.find_element(*SUCCESS_PANEL).is_displayed(), "Панель входа не показана"
        assert not driver.find_element(*LOGIN_FORM).is_displayed(), "Форма входа не скрылась"
        assert driver.execute_script("return localStorage.getItem('authUser');") == login.strip(), \
            "Авторизованный пользователь не сохранён"


@pytest.mark.parametrize("login, password, expected_text", g_get_invalid_params())
@pytest.mark.negative
@allure.feature("Авторизация")
@allure.title("Авторизация отклонена: {login}")
@allure.severity(allure.severity_level.CRITICAL)
def test_negative_login(driver, base_url, wait_timeout, login, password, expected_text):
    actual_result = field_fills(driver, login, password, base_url, wait_timeout)

    with allure.step("Проверить отказ в авторизации"):
        assert actual_result == expected_text, f"Ожидалось '{expected_text}', получено '{actual_result}'"
        assert driver.find_element(*LOGIN_FORM).is_displayed(), "Форма входа неожиданно скрылась"
        assert not driver.find_element(*SUCCESS_PANEL).is_displayed(), "Форма пропустила неверные данные"
        assert driver.execute_script("return localStorage.getItem('authUser');") is None, \
            "Неверные данные привели к сохранению авторизации"
