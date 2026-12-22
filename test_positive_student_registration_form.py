import allure
import pytest

from helpers.student_registration_form_h import (
    create_test_image, fill_entire_form, get_expected_registration,
)

pytestmark = pytest.mark.selenium


@allure.feature("Регистрация студента")
class TestAutomationForm:

    @allure.title("Регистрация студента со всеми данными")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_fill_entire_form(self, driver, base_url, wait_timeout, tmp_path):
        image_path = create_test_image(tmp_path)
        actual_result = fill_entire_form(driver, base_url, wait_timeout, image_path)

        with allure.step("Сравнить все данные регистрации с ожидаемыми"):
            expected_result = get_expected_registration()
            assert actual_result == expected_result, "Данные в таблице отличаются от отправленных"
