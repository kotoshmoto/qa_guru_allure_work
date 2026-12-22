import logging
import os
import warnings

import allure


@allure.step("Отправить сообщение пользователю {user}")
def send_message(user, text):
    if not user.strip():
        raise ValueError("Имя пользователя не должно быть пустым")

    message = f"Сообщение для {user}: {text}"
    print(message)
    return message


def calculate_total(price, count):
    if count < 0:
        raise ValueError("Количество не может быть отрицательным")

    result = price * count
    print(f"Итого: {result}")
    return result


def print_environment():
    environment = os.getenv("DEMO_ENV", "local")
    print(f"Окружение: {environment}")
    return environment


def save_message(path, message):
    path.write_text(message, encoding="utf-8")
    logging.getLogger(__name__).info("Сообщение сохранено: %s", path.name)
    print(f"Создан файл: {path.name}")
    return path


def send_legacy_message(user):
    warnings.warn("Используйте send_message", DeprecationWarning, stacklevel=2)
    return send_message(user, "Учебный пример устаревшего метода")
