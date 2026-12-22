import unittest
from unittest.mock import patch

from examples.mocking.registration_h import register_user


EMAIL = "qaguru@qa.guru"
NOTIFICATION_FUNCTION = "examples.mocking.registration_h.send_notification"


class TestRegistrationWithUnittest(unittest.TestCase):

    @patch(NOTIFICATION_FUNCTION, return_value=True, autospec=True)
    def test_successful_registration(self, notification_mock):
        actual_result = register_user(EMAIL)

        self.assertEqual(actual_result, "Пользователь зарегистрирован")
        notification_mock.assert_called_once_with(EMAIL)

    def test_invalid_email(self):
        for email in ["", "wrong_email", "@qa.guru", "qaguru@", "a@b@c"]:
            with self.subTest(email=email):
                with patch(NOTIFICATION_FUNCTION, autospec=True) as notification_mock:
                    actual_result = register_user(email)

                    self.assertEqual(actual_result, "Некорректный email")
                    notification_mock.assert_not_called()

    @patch(
        NOTIFICATION_FUNCTION,
        side_effect=ConnectionError("Учебная ошибка соединения"),
        autospec=True,
    )
    def test_notification_connection_error(self, notification_mock):
        actual_result = register_user(EMAIL)

        self.assertEqual(actual_result, "Сервис уведомлений недоступен")
        notification_mock.assert_called_once_with(EMAIL)

    @patch(NOTIFICATION_FUNCTION, return_value=False, autospec=True)
    def test_notification_not_sent(self, notification_mock):
        actual_result = register_user(EMAIL)

        self.assertEqual(actual_result, "Уведомление не отправлено")
        notification_mock.assert_called_once_with(EMAIL)


if __name__ == "__main__":
    unittest.main(verbosity=2)
