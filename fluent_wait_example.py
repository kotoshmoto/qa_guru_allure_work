import allure
import pytest
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

USERNAME_INPUT = (By.ID, "userName")
USER_EMAIL_INPUT = (By.ID, "userEmail")
CURRENT_ADDRESS_INPUT = (By.ID, "currentAddress")
PERMANENT_ADDRESS_INPUT = (By.ID, "permanentAddress")
SUBMIT_BUTTON = (By.ID, "submit")
OUTPUT_BLOCK = (By.ID, "output")

pytestmark = pytest.mark.selenium


@allure.feature("Текстовая форма")
@allure.title("Введённые данные отображаются после отправки формы")
@allure.severity(allure.severity_level.NORMAL)
def test_field_fills(driver, base_url, wait_timeout):
    # 1. Открытие тестовой страницы
    with allure.step("Открыть текстовую форму"):
        driver.get(f"{base_url}/text-box.html")
        WebDriverWait(driver, wait_timeout).until(EC.visibility_of_element_located(USERNAME_INPUT))

    # 2. Заполнение полей формы
    with allure.step("Заполнить имя, почту и адреса"):
        driver.find_element(*USERNAME_INPUT).send_keys("Иван Иванов")
        driver.find_element(*USER_EMAIL_INPUT).send_keys("ivan@example.com")
        driver.find_element(*CURRENT_ADDRESS_INPUT).send_keys("ул. Ленина, дом 1")
        driver.find_element(*PERMANENT_ADDRESS_INPUT).send_keys("ул. Пушкина, дом 10")

    # Скролл до кнопки и клик
    with allure.step("Отправить форму"):
        submit_button = driver.find_element(*SUBMIT_BUTTON)
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
        submit_button.click()

    # 3. Настройка Fluent Wait
    # timeout: максимальное время ожидания (10 секунд)
    # poll_frequency: интервал опроса страницы (0.5 секунды)
    # ignored_exceptions: список игнорируемых исключений во время опроса
    fluent_wait = WebDriverWait(
        driver,
        timeout=wait_timeout,
        poll_frequency=0.5,
        ignored_exceptions=[NoSuchElementException, StaleElementReferenceException]
    )

    # 4. Ожидание появления блока с результатами (id="output")
    with allure.step("Проверить все отправленные значения"):
        output_block = fluent_wait.until(EC.visibility_of_element_located(OUTPUT_BLOCK))
        actual_result = output_block.text
        allure.attach(actual_result, "Результат формы", allure.attachment_type.TEXT)
        for expected_text in (
            "Иван Иванов", "ivan@example.com", "ул. Ленина, дом 1", "ул. Пушкина, дом 10"
        ):
            assert expected_text in actual_result, f"В результате нет значения: {expected_text}"
        print("Тест пройден! Все данные отображаются в результате.")
