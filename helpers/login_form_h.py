import allure
from selenium.webdriver.support.ui import WebDriverWait


@allure.step("Получить сообщение об авторизации")
def get_result_message(driver, error_locator, welcome_locator, wait_timeout=10) -> str:
    def read_visible_message(browser):
        for locator in (error_locator, welcome_locator):
            for element in browser.find_elements(*locator):
                if element.is_displayed() and element.text:
                    return element.text
        return False

    message = WebDriverWait(driver, wait_timeout).until(
        read_visible_message,
        message="После отправки формы не появилось сообщение об авторизации",
    )
    allure.attach(message, "Сообщение формы", allure.attachment_type.TEXT)
    return message
