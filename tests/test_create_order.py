import allure
import pytest

from api.order_api import OrderApi


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth(self, registered_user):
        ingredients_response = OrderApi.get_ingredients()
        ingredient_ids = [item["_id"] for item in ingredients_response.json()["data"]]

        response = OrderApi.create_order(
            ingredient_ids[:2],
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        ingredients_response = OrderApi.get_ingredients()
        ingredient_ids = [item["_id"] for item in ingredients_response.json()["data"]]

        response = OrderApi.create_order(ingredient_ids[:2])

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, registered_user):
        ingredients_response = OrderApi.get_ingredients()
        ingredient_ids = [item["_id"] for item in ingredients_response.json()["data"]]

        response = OrderApi.create_order(
            ingredient_ids[:3],
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        response = OrderApi.create_order(
            [],
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @pytest.mark.xfail(
        reason="API returns 500 Internal Server Error on invalid ingredient hash — server bug",
        strict=False,
    )
    def test_create_order_with_invalid_hash(self, registered_user):
        response = OrderApi.create_order(
            ["invalid_hash_12345"],
            access_token=registered_user["access_token"]
        )

        assert response.status_code < 500, (
            f"Ожидался статус 4xx, получено {response.status_code}: {response.text}"
        )