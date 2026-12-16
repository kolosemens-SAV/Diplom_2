import allure
from api.user_api import UserApi
from helpers.data_generator import generate_random_email, generate_random_name


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_cleanup):
        email = generate_random_email()
        response = UserApi.register(email, "password123", generate_random_name())

        access_token = response.json().get("accessToken")
        user_cleanup(access_token)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert access_token is not None
        assert "accessToken" in response.json()

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_duplicate_user(self, registered_user):
        response = UserApi.register(
            registered_user["email"],
            registered_user["password"],
            registered_user["name"]
        )

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field(self):
        import requests
        from config import BASE_URL

        response = requests.post(
            f"{BASE_URL}/auth/register",
            json={
                "email": generate_random_email(),
                "password": "password123"
            }
        )

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"