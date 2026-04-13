import pytest
import allure

from helpers import generate_courier_payload, create_courier, get_courier_id, delete_courier


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать; успешный запрос возвращает 201 и тело ответа содержит ok:true")
    def test_create_courier_success(self):
        payload = generate_courier_payload()
        response = create_courier(payload)
        courier_id = get_courier_id(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        delete_courier(courier_id)

    
    
    @allure.title("Нельзя создать двух одинаковых курьеров; повторный запрос возвращает 409")
    def test_impossible_create_two_same_couriers(self, courier):
        payload, courier_id = courier
        second_response = create_courier(payload)

        assert second_response.status_code == 409
        assert second_response.json()["message"] == "Этот логин уже используется"

    
    
    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_create_courier_with_existing_login_returns_error(self, courier):
        payload, courier_id = courier
        duplicate_payload = {
            "login": payload["login"],
            "password": generate_courier_payload()["password"],
            "firstName": generate_courier_payload()["firstName"]
        }
        response = create_courier(duplicate_payload)

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется"

    
    
    @allure.title("Нельзя создать курьера без логина — возвращается 400")
    def test_create_courier_without_login(self):
        payload = generate_courier_payload()
        del payload["login"]
        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    
    
    @allure.title("Нельзя создать курьера без пароля — возвращается 400")
    def test_create_courier_without_password(self):
        payload = generate_courier_payload()
        del payload["password"]
        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    
    
    @allure.title("Нельзя создать курьера без имени — возвращается 400")
    def test_create_courier_without_first_name(self):
        payload = generate_courier_payload()
        del payload["firstName"]
        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
