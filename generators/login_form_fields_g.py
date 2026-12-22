import pytest



def g_get_valid_params():
    return [
        pytest.param("user1", "password1", "Welcome, user1!", id="valid_credentials"),
        pytest.param("  user1  ", "  password1  ", "Welcome, user1!", id="trim_spaces"),
    ]


def g_get_invalid_params():
    return [
        pytest.param("user1", "wrong_password", "Wrong login or password", id="wrong_password"),
        pytest.param("unknown", "password1", "Wrong login or password", id="unknown_user"),
        pytest.param("", "password1", "Login is required (minimum 3 characters)", id="empty_login"),
        pytest.param("user1", "", "Password is required (minimum 6 characters)", id="empty_password"),
        pytest.param("", "", "Login and password are required (minimum 3 and 6 characters)", id="empty_fields"),
        pytest.param("ab", "password1", "Login must be at least 3 characters", id="short_login"),
        pytest.param("user1", "12345", "Password must be at least 6 characters", id="short_password"),
        pytest.param("USER1", "password1", "Wrong login or password", id="login_case_sensitive"),
        pytest.param("user1' OR '1'='1", "' OR '1'='1", "Wrong login or password", id="sql_like_text"),
    ]
