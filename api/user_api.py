import allure
import requests
from config import BASE_URL


class UserApi:
    """Методы для работы с эндпоинтами пользователя."""

    @staticmethod
    @allure.step("Регистрация пользователя: POST /auth/register")
    def register(email, password, name):
        """Регистрация нового пользователя."""
        return requests.post(
            f"{BASE_URL}/auth/register",
            json={"email": email, "password": password, "name": name}
        )

    @staticmethod
    @allure.step("Авторизация пользователя: POST /auth/login")
    def login(email, password):
        """Авторизация пользователя."""
        return requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": email, "password": password}
        )

    @staticmethod
    @allure.step("Удаление пользователя: DELETE /auth/user")
    def delete(access_token):
        """Удаление пользователя."""
        return requests.delete(
            f"{BASE_URL}/auth/user",
            headers={"Authorization": access_token}
        )