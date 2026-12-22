def send_notification(email):
    print(f"Отправляем уведомление на {email}")
    return True


def register_user(email):
    print(f"Регистрируем пользователя {email}")

    if email.count("@") != 1:
        return "Некорректный email"
    name, domain = email.split("@")
    if not name or not domain:
        return "Некорректный email"

    try:
        is_sent = send_notification(email)
    except ConnectionError:
        return "Сервис уведомлений недоступен"

    if not is_sent:
        return "Уведомление не отправлено"
    return "Пользователь зарегистрирован"
