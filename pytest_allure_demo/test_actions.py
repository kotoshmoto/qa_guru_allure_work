import allure
import pytest

from pytest_allure_demo.action_data_g import g_get_message_params, g_get_roles
from pytest_allure_demo.actions_h import save_message, send_message

pytestmark = pytest.mark.demo


@allure.feature("Сообщения")
@pytest.mark.smoke
@allure.title("Сообщение пользователю {user}: {param_id}")
@pytest.mark.parametrize("user, text, expected_text", g_get_message_params())
def test_send_message(user, text, expected_text, capsys):
    actual_result = send_message(user, text)

    with allure.step("Проверить возвращенный результат и вывод print"):
        assert actual_result == expected_text, "Вернулось неверное сообщение"
        assert capsys.readouterr().out == expected_text + "\n"


def test_fixture_params(recipient, capsys):
    actual_result = send_message(recipient, "Добро пожаловать")
    assert actual_result == f"Сообщение для {recipient}: Добро пожаловать"
    assert actual_result in capsys.readouterr().out


@pytest.mark.parametrize("prepared_user", ["  Иван  ", " Анна"], indirect=True, ids=["ivan_spaces", "anna_spaces"])
def test_indirect_params(prepared_user, capsys):
    actual_result = send_message(prepared_user, "Имя подготовлено")
    assert prepared_user in ("Иван", "Анна")
    assert actual_result == f"Сообщение для {prepared_user}: Имя подготовлено"
    assert actual_result in capsys.readouterr().out


@pytest.mark.parametrize("user", ["Иван", "Анна"], ids=["ivan", "anna"])
@pytest.mark.parametrize("text", ["Привет", "Пока"], ids=["hello", "bye"])
def test_stacked_params(user, text):
    assert send_message(user, text) == f"Сообщение для {user}: {text}"


def test_generated_params(generated_role, env, capsys):
    actual_result = send_message(generated_role, f"Доступ к {env}")
    assert generated_role in g_get_roles(env)
    assert actual_result == f"Сообщение для {generated_role}: Доступ к {env}"
    assert actual_result in capsys.readouterr().out


@allure.feature("Сообщения")
@allure.title("Сохранение сообщения в файл")
def test_message_attachments(tmp_path):
    message = send_message("Иван", "Привет")

    with allure.step("Сохранить сообщение и проверить текст"):
        path = save_message(tmp_path / "message.txt", message)
        allure.attach.file(str(path), name="Сообщение", attachment_type=allure.attachment_type.TEXT)
        assert path.read_text(encoding="utf-8") == "Сообщение для Иван: Привет"
