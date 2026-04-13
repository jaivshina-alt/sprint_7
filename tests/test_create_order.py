import pytest
import requests
import allure

from urls import SERVICE_URL, ORDERS_PATH
from data import ORDER_DATA


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета; успешный запрос возвращает 201 и тело ответа содержит track")
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        payload = ORDER_DATA.copy()
        payload["color"] = color

        response = requests.post(SERVICE_URL + ORDERS_PATH, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()
