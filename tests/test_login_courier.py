from api_pages.courier_page import CourierPage
from response_message import ErrorsMessages


class TestLoginCourier:

    def test_login_courier_with_valide_data_returns_200_and_id(self, courier_with_payload):
        courier, payload = courier_with_payload

        r = courier.login_courier(payload)
        assert r.status_code == 200
        assert 'id' in r.json()

    def test_login_courier_without_login_returns_400_and_error(self, delete_courier):
        courier, payload = delete_courier

        payload = {
            "password": courier.courier_dict.password
        }

        r = courier.login_courier(payload)
        assert r.status_code == 400
        assert r.r.text == ErrorsMessages.LOGIN_NOT_ENOUGH_DATA

    def test_login_courier_without_password_returns_400_and_error(self, delete_courier):
        courier, payload = delete_courier

        courier.register_courier()
        payload = {
            "login": courier.courier_dict.login
        }

        r = courier.login_courier(payload)
        assert r.status_code == 400
        assert r.text == ErrorsMessages.LOGIN_NOT_ENOUGH_DATA

    def test_login_courier_with_wrong_login_returns_404_and_error(self, delete_courier):
        courier, payload = delete_courier

        courier.register_courier()
        payload = {
            "login": "wrong_login",
            "password": courier.courier_dict.password
        }

        r = courier.login_courier(payload)
        assert r.status_code == 404
        assert r.text == ErrorsMessages.LOGIN_NOT_FOUND

    def test_login_courier_with_wrong_password_returns_404_and_error(self, delete_courier):
        courier, payload = delete_courier

        courier.register_courier()
        payload = {
            "login": courier.courier_dict.login,
            "password": "wrong_password"
        }

        r = courier.login_courier(payload)
        assert r.status_code == 404
        assert r.text == ErrorsMessages.LOGIN_NOT_FOUND

    def test_login_courier_with_nonexistent_user_returns_404_and_error(self):
        courier = CourierPage()

        payload = {
            "login": "nonexistent_user",
            "password": "any_password"
        }

        r = courier.login_courier(payload)
        assert r.status_code == 404
        assert r.text == ErrorsMessages.LOGIN_NOT_FOUND
        