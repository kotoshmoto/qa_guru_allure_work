import pytest


def g_get_message_params():
    return [
        pytest.param("Иван", "Привет", "Сообщение для Иван: Привет", id="hello"),
        pytest.param("Анна", "Заказ готов", "Сообщение для Анна: Заказ готов", id="order"),
    ]


def g_get_roles(environment):
    return ["reader"] if environment == "prod" else ["reader", "editor"]
