import base64
import json
from pathlib import Path

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from generators import student_registration_form_const as locators
from helpers.close_banner_h import close_banner
from helpers.waiting_for_page_download_h import waiting_page_downloaded


@allure.step("Подготовить изображение для загрузки")
def create_test_image(directory) -> Path:
    image_path = Path(directory) / "test_image.png"
    image_path.write_bytes(base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC"
    ))
    return image_path


@allure.step("Заполнить форму регистрации студента")
def fill_entire_form(driver, base_url, wait_timeout, image_path):
    wait = WebDriverWait(driver, wait_timeout)

    with allure.step("Открыть форму"):
        driver.get(f"{base_url}/automation-practice-form.html")
        waiting_page_downloaded(wait)
    close_banner(wait)

    with allure.step("Заполнить личные данные"):
        wait.until(EC.element_to_be_clickable(locators.FIRSTNAME_INPUT)).send_keys("Иван")
        driver.find_element(*locators.LASTNAME_INPUT).send_keys("Петров")
        driver.find_element(*locators.USER_EMAIL_INPUT).send_keys("ivan.petrov@example.com")
        driver.find_element(*locators.GENDER_MALE_LABEL).click()
        driver.find_element(*locators.USER_NUMBER_INPUT).send_keys("9991234567")

    with allure.step("Выбрать дату рождения: 25 декабря 1995"):
        driver.find_element(*locators.DATE_INPUT).click()
        wait.until(EC.visibility_of_element_located(locators.DATE_PICKER))
        Select(driver.find_element(*locators.MONTH_SELECT)).select_by_value("11")
        Select(driver.find_element(*locators.YEAR_SELECT)).select_by_value("1995")
        wait.until(EC.element_to_be_clickable(locators.DAY_ELEMENT)).click()

    with allure.step("Выбрать предмет и увлечения"):
        subjects_input = wait.until(EC.element_to_be_clickable(locators.SUBJECTS_INPUT))
        subjects_input.send_keys("Computer Science")
        subjects_input.send_keys(Keys.ENTER)
        driver.find_element(*locators.HOBBY_SPORTS).click()
        driver.find_element(*locators.HOBBY_MUSIC).click()

    with allure.step("Загрузить картинку и заполнить адрес"):
        driver.find_element(*locators.UPLOAD_INPUT).send_keys(str(Path(image_path).resolve()))
        driver.find_element(*locators.CURRENT_ADDRESS_INPUT).send_keys(
            "123456, г. Москва, ул. Ленина, д. 1"
        )
        allure.attach.file(str(image_path), name="Загружаемое изображение", attachment_type=allure.attachment_type.PNG)

    with allure.step("Выбрать штат NCR и город Delhi"):
        state_dropdown = wait.until(EC.element_to_be_clickable(locators.STATE_DROPDOWN))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", state_dropdown)
        state_dropdown.click()
        wait.until(EC.element_to_be_clickable(locators.STATE_OPTION)).click()
        wait.until(EC.element_to_be_clickable(locators.CITY_DROPDOWN)).click()
        wait.until(EC.element_to_be_clickable(locators.CITY_OPTION)).click()

    with allure.step("Отправить форму и прочитать результат"):
        submit_button = wait.until(EC.element_to_be_clickable(locators.SUBMIT_BUTTON))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
        submit_button.click()
        modal_title = wait.until(EC.visibility_of_element_located(locators.MODAL_TITLE))
        assert modal_title.text == "Thanks for submitting the form", "Нет подтверждения отправки формы"
        result_table = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".table-responsive")))
        actual_result = {}
        for row in result_table.find_elements(By.CSS_SELECTOR, "tbody tr"):
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) == 2:
                actual_result[cells[0].text] = cells[1].text
        allure.attach(
            json.dumps(actual_result, ensure_ascii=False, indent=2),
            "Данные регистрации", allure.attachment_type.JSON,
        )
        return actual_result


def get_expected_registration():
    return {
        "Student Name": "Иван Петров",
        "Student Email": "ivan.petrov@example.com",
        "Gender": "Male",
        "Mobile": "9991234567",
        "Date of Birth": "25 Dec 1995",
        "Subjects": "Computer Science",
        "Hobbies": "Sports, Music",
        "Picture": "test_image.png",
        "Address": "123456, г. Москва, ул. Ленина, д. 1",
        "State and City": "NCR Delhi",
    }
