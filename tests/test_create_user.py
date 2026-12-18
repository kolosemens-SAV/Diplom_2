import allure

from api.user_api import UserApi
from helpers.data_generator import generate_random_email, generate_random_name


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_cleanup):
        email = generate_random_email()
        response = UserApi.register(email, "password123", generate_random_name())

        # Регистрируем через тест (шаг регистрации), а удаляем через фикстуру
        user_cleanup(response.json()["accessToken"])

        assert response.status_code == 200
        assert response.json()["success"] is True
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
        response = UserApi.register(
            email=generate_random_email(),
            password="password123",
            name=""
        )

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"