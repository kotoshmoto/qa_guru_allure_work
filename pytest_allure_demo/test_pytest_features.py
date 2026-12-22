import logging
import os
import sys

import allure
import pytest

from pytest_allure_demo.actions_h import (
    calculate_total,
    print_environment,
    save_message,
    send_legacy_message,
    send_message,
)

pytestmark = pytest.mark.demo


@allure.feature("Сообщения")
class TestMessages:
    def test_greeting(self, greeting):
        assert send_message("Анна", greeting) == "Сообщение для Анна: Привет от Иван"

    def test_empty_name(self, empty_name):
        with pytest.raises(ValueError, match="Имя пользователя"):
            send_message(empty_name, "Привет")


@pytest.mark.usefixtures("notification_enabled")
def test_usefixtures():
    assert os.environ["DEMO_NOTIFICATIONS"] == "enabled"


def test_print_with_monkeypatch(monkeypatch, capsys):
    monkeypatch.setenv("DEMO_ENV", "staging")
    assert print_environment() == "staging"
    assert capsys.readouterr().out == "Окружение: staging\n"


def test_file_and_log(tmp_path, caplog, capsys):
    with caplog.at_level(logging.INFO):
        actual_path = save_message(tmp_path / "message.txt", "Домашнее задание готово")

    assert actual_path.read_text(encoding="utf-8") == "Домашнее задание готово"
    assert "Сообщение сохранено: message.txt" in caplog.text
    assert capsys.readouterr().out == "Создан файл: message.txt\n"


@pytest.mark.parametrize("count", [-1, -5])
def test_negative_count(count):
    with pytest.raises(ValueError, match="Количество не может быть отрицательным"):
        calculate_total(10, count)


def test_approx():
    assert calculate_total(0.1, 3) == pytest.approx(0.3)


def test_warning(capsys):
    with pytest.warns(DeprecationWarning, match="Используйте send_message"):
        actual_result = send_legacy_message("Иван")
    assert actual_result == "Сообщение для Иван: Учебный пример устаревшего метода"
    assert actual_result in capsys.readouterr().out


@pytest.mark.skip(reason="Учебный пример skip: отправка SMS еще не реализована")
def test_sms_delivery():
    send_message("Иван", "Доставка SMS")


@pytest.mark.skipif(sys.platform != "win32", reason="Учебный пример только для Windows")
def test_windows_environment():
    assert os.name == "nt"
    assert send_message("Windows", "Проверка платформы") == "Сообщение для Windows: Проверка платформы"


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="Учебный дефект: пробелы в имени не удаляются")
def test_known_whitespace_issue():
    assert send_message(" Иван ", "Привет") == "Сообщение для Иван: Привет"
