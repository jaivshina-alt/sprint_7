import requests
import allure

from urls import SERVICE_URL, ORDERS_PATH


@allure.feature("Получение списка заказов")
class TestGetOrdersList:

    @allure.title("Тело ответа возвращается список заказов")
    def test_get_orders_list(self):
        response = requests.get(SERVICE_URL + ORDERS_PATH)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
