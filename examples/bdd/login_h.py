VALID_EMAIL = "qaguru@qa.guru"
VALID_PASSWORD = "qaguru"


def login(email, password):
    print(f"Выполняем вход для пользователя {email}")

    if email.lower() != VALID_EMAIL:
        return "Такого пользователя не существует"
    if password != VALID_PASSWORD:
        return "Неверный пароль"
    return "Вы успешно вошли"
