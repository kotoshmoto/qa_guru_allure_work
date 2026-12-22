Feature: Авторизация в учебном приложении

    Scenario Outline: Проверка результата входа
        Given пользователь вводит email "<email>" и пароль "<password>"
        When пользователь выполняет вход
        Then результат входа равен "<expected_text>"

        Examples:
            | email           | password   | expected_text                    |
            | qaguru@qa.guru  | qaguru     | Вы успешно вошли                 |
            | QAGURU@QA.GURU  | qaguru     | Вы успешно вошли                 |
            | qaguru@qa.guru  | wrong_pass | Неверный пароль                  |
            | unknown@qa.guru | qaguru     | Такого пользователя не существует |
