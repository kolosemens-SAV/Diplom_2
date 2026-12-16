import allure
from api.order_api import OrderApi


def _get_ingredient_ids(count):
    """Хелпер: получить count id ингредиентов из API."""
    response = OrderApi.get_ingredients()
    return [item["_id"] for item in response.json()["data"]][:count]


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth(self, registered_user):
        ingredient_ids = _get_ingredient_ids(2)

        response = OrderApi.create_order(
            ingredient_ids,
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        ingredient_ids = _get_ingredient_ids(2)

        response = OrderApi.create_order(ingredient_ids)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, registered_user):
        ingredient_ids = _get_ingredient_ids(3)

        response = OrderApi.create_order(
            ingredient_ids,
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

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
    def test_create_order_with_invalid_hash(self, registered_user):
        response = OrderApi.create_order(
            ["invalid_hash_12345"],
            access_token=registered_user["access_token"]
        )

        assert response.status_code == 500