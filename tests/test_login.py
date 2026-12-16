import allure
from api.user_api import UserApi


@allure.feature("Логин пользователя")
class TestLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, registered_user):
        response = UserApi.login(
            registered_user["email"],
            registered_user["password"]
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_invalid_credentials(self):
        response = UserApi.login("wrong@email.ru", "wrong_password")

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"