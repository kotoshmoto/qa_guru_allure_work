import allure
import pytest
from pytest_bdd import given, parsers, scenario, then, when

from examples.bdd.login_h import login


pytestmark = pytest.mark.bdd


@allure.feature("pytest-bdd")
@allure.severity(allure.severity_level.NORMAL)
@scenario("login.feature", "Проверка результата входа")
def test_login_result():
    pass


@given(
    parsers.parse('пользователь вводит email "{email}" и пароль "{password}"'),
    target_fixture="login_data",
)
def prepare_login_data(email, password):
    with allure.step("Подготовить данные для входа"):
        return {"email": email, "password": password}


@when("пользователь выполняет вход", target_fixture="actual_result")
def perform_login(login_data):
    with allure.step("Выполнить вход в учебное приложение"):
        return login(login_data["email"], login_data["password"])


@then(parsers.parse('результат входа равен "{expected_text}"'))
def check_login_result(actual_result, expected_text):
    with allure.step("Сравнить фактический результат с ожидаемым"):
        allure.attach(actual_result, "Результат входа", allure.attachment_type.TEXT)
        assert actual_result == expected_text, \
            f"Ожидали '{expected_text}', получили '{actual_result}'"
