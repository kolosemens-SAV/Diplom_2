import pytest
from api.user_api import UserApi
from helpers.data_generator import generate_random_email, generate_random_name


@pytest.fixture
def user_cleanup():
    """Фикстура для удаления пользователей, созданных в тестах.

    Возвращает функцию, в которую нужно передать access_token —
    после теста пользователь будет удалён.
    """
    tokens_to_delete = []

    def _add_token(access_token):
        if access_token:
            tokens_to_delete.append(access_token)

    yield _add_token

    for token in tokens_to_delete:
        UserApi.delete(token)


@pytest.fixture
def registered_user():
    """Создаёт пользователя и удаляет его после теста.

    Используется в тестах, где регистрация НЕ является проверяемым действием.
    """
    email = generate_random_email()
    password = "password123"
    name = generate_random_name()

    response = UserApi.register(email, password, name)
    assert response.status_code == 200, (
        f"Не удалось создать пользователя в фикстуре: "
        f"status={response.status_code}, body={response.text}"
    )
    data = response.json()
    access_token = data.get("accessToken")
    assert access_token, f"В ответе регистрации нет accessToken: {data}"

    yield {
        "email": email,
        "password": password,
        "name": name,
        "access_token": access_token
    }

    UserApi.delete(access_token)