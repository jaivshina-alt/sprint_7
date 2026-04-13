import allure

from helpers import login_courier


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться; успешный запрос возвращает 200 и id")
    def test_courier_can_login(self, courier):
        payload, courier_id = courier
        response = login_courier({
            "login": payload["login"],
            "password": payload["password"]
        })

        assert response.status_code == 200
        assert "id" in response.json()

    
    
    @allure.title("Авторизация без пароля возвращает 400")
    def test_sign_in_without_password(self):
        response = login_courier({"login": "testlogin123"})

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    
    
    @allure.title("Авторизация без логина возвращает 400")
    def test_sign_in_without_login(self):
        response = login_courier({"password": "testpassword456"})

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    
    
    @allure.title("Авторизация с неверным логином возвращает 404")
    def test_sign_in_with_wrong_login_returns_error(self, courier):
        payload, courier_id = courier
        response = login_courier({
            "login": "wronglogin_xyzxyz",
            "password": payload["password"]
        })

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    
    
    @allure.title("Авторизация с неверным паролем возвращает 404")
    def test_sign_in_with_wrong_password_returns_error(self, courier):
        payload, courier_id = courier
        response = login_courier({
            "login": payload["login"],
            "password": "wrongpassword_xyzxyz"
        })

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    
    
    @allure.title("Авторизация несуществующего курьера возвращает 404")
    def test_login_nonexistent_courier_returns_error(self):
        response = login_courier({
            "login": "nonexistentlogin_xyzxyz",
            "password": "nonexistentpassword_xyzxyz"
        })

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
