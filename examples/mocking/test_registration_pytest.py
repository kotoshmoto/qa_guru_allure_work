import allure
import pytest

from examples.mocking.registration_h import register_user


pytestmark = [pytest.mark.unit, pytest.mark.mock]

EMAIL = "qaguru@qa.guru"
NOTIFICATION_FUNCTION = "examples.mocking.registration_h.send_notification"


@allure.feature("Мокирование в pytest")
class TestRegistrationWithPytest:

    @allure.title("Успешная регистрация: return_value и проверка вызова")
    def test_successful_registration(self, mocker, capsys):
        with allure.step("Подменить отправку уведомления"):
            notification_mock = mocker.patch(
                NOTIFICATION_FUNCTION, return_value=True, autospec=True,
            )

        with allure.step("Зарегистрировать пользователя и проверить результат"):
            actual_result = register_user(EMAIL)
            assert actual_result == "Пользователь зарегистрирован"
            notification_mock.assert_called_once_with(EMAIL)
            assert f"Регистрируем пользователя {EMAIL}" in capsys.readouterr().out

    @allure.title("Невалидный email: уведомление не вызывается")
    @pytest.mark.parametrize("email", ["", "wrong_email", "@qa.guru", "qaguru@", "a@b@c"])
    def test_invalid_email(self, mocker, email):
        notification_mock = mocker.patch(NOTIFICATION_FUNCTION, autospec=True)

        with allure.step("Проверить отказ до вызова отправки"):
            actual_result = register_user(email)
            assert actual_result == "Некорректный email"
            notification_mock.assert_not_called()

    @allure.title("Сервис уведомлений недоступен: side_effect")
    def test_notification_connection_error(self, mocker):
        notification_mock = mocker.patch(
            NOTIFICATION_FUNCTION,
            side_effect=ConnectionError("Учебная ошибка соединения"),
            autospec=True,
        )

        with allure.step("Проверить обработку ошибки зависимости"):
            actual_result = register_user(EMAIL)
            assert actual_result == "Сервис уведомлений недоступен"
            notification_mock.assert_called_once_with(EMAIL)

    @allure.title("Отправка вернула False: проверка неуспешного результата")
    def test_notification_not_sent(self, mocker):
        notification_mock = mocker.patch(
            NOTIFICATION_FUNCTION, return_value=False, autospec=True,
        )

        with allure.step("Проверить результат неуспешной отправки"):
            actual_result = register_user(EMAIL)
            assert actual_result == "Уведомление не отправлено"
            notification_mock.assert_called_once_with(EMAIL)
