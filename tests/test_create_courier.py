from api_pages.courier_page import CourierPage
from response_message import SuccessMessages, ErrorsMessages


class TestCreateCourier:

    def test_register_courier_with_all_data_returns_201_and_ok_true(self, delete_courier):
        courier, created_couriers = delete_courier

        r = courier.register_courier()
        created_couriers.append(courier.courier_dict)
        assert r.status_code == 201
        assert r.text == SuccessMessages.CREATE_SUCCESS

    def test_register_courier_with_duplicate_login_returns_409_and_error_message(self, courier_with_payload):
        courier, payload = courier_with_payload

        r = courier.register_courier(payload)
        assert r.status_code == 409
        assert r.text == ErrorsMessages.CREATE_LOGIN_ALREADY_USED

    def test_register_courier_without_password_returns_400_and_error_message(self, delete_courier):
        courier, payload = delete_courier

        payload = {
            "login": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == ErrorsMessages.CREATE_NOT_ENOUGH_DATA

    def test_register_courier_without_login_returns_400_and_error_message(self, delete_courier):
        courier, payload = delete_courier

        payload = {
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == ErrorsMessages.CREATE_NOT_ENOUGH_DATA

    def test_register_courier_with_empty_login_returns_400_and_error_message(self, delete_courier):
        courier, payload = delete_courier

        payload = {
            "login": "",
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == ErrorsMessages.CREATE_NOT_ENOUGH_DATA

    def test_register_courier_with_empty_password_returns_400_and_error_message(self, delete_courier):
        courier, payload = delete_courier

        payload = {
            "login": courier.generate_random_string(10),
            "password": ""
        }
        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == ErrorsMessages.CREATE_NOT_ENOUGH_DATA

    def test_register_courier_without_first_name_returns_201_and_ok_true(self, delete_courier):
        courier, created_couriers = delete_courier

        payload = {
            "login": courier.generate_random_string(10),
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        created_couriers.append(courier.courier_dict)
        assert r.status_code == 201
        assert r.text == SuccessMessages.CREATE_SUCCESS

