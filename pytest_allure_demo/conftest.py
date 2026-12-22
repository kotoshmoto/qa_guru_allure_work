import pytest

from pytest_allure_demo.action_data_g import g_get_roles


@pytest.fixture(scope="session", autouse=True)
def demo_session():
    print("Начало тестирования")
    yield
    print("Конец тестирования")


@pytest.fixture(scope="package")
def sender():
    return "Иван"


@pytest.fixture(scope="module")
def greeting(sender):
    return f"Привет от {sender}"


@pytest.fixture(scope="class")
def empty_name():
    return ""


@pytest.fixture(autouse=True)
def demo_lifecycle():
    print("Подготовка учебного теста")
    yield
    print("Завершение учебного теста")


@pytest.fixture
def notification_enabled(monkeypatch):
    monkeypatch.setenv("DEMO_NOTIFICATIONS", "enabled")


@pytest.fixture(params=["Иван", "Анна"], ids=["ivan", "anna"])
def recipient(request):
    return request.param


@pytest.fixture
def prepared_user(request):
    print("Подготавливаем имя из indirect-параметра")
    return request.param.strip()


def pytest_generate_tests(metafunc):
    if "generated_role" in metafunc.fixturenames:
        roles = g_get_roles(metafunc.config.getoption("--env"))
        metafunc.parametrize("generated_role", roles, ids=roles)
