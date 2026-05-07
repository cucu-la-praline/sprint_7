from api_pages.courier_page import CourierPage


class TestCreateCourier:

    def test_register_courier_with_all_data_returns_201_and_ok_true(self):
        courier = CourierPage()

        r = courier.register_courier()
        assert r.status_code == 201
        assert r.text == '{"ok":true}'

    def test_register_courier_with_duplicate_login_returns_409_and_error_message(self):
        courier = CourierPage()

        payload = {
            "login": courier.generate_random_string(10),
            "password": courier.generate_random_string(10)
        }

        courier.register_courier(payload)
        r = courier.register_courier(payload)
        assert r.status_code == 409
        assert r.text == '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'

    def test_register_courier_without_password_returns_400_and_error_message(self):
        courier = CourierPage()

        payload = {
            "login": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    def test_register_courier_without_login_returns_400_and_error_message(self):
        courier = CourierPage()

        payload = {
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    def test_register_courier_with_empty_login_returns_400_and_error_message(self):
        courier = CourierPage()

        payload = {
            "login": "",
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    def test_register_courier_with_empty_password_returns_400_and_error_message(self):
        courier = CourierPage()

        payload = {
            "login": courier.generate_random_string(10),
            "password": ""
        }
        r = courier.register_courier(payload)
        assert r.status_code == 400
        assert r.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    def test_register_courier_without_first_name_returns_201_and_ok_true(self):
        courier = CourierPage()

        payload = {
            "login": courier.generate_random_string(10),
            "password": courier.generate_random_string(10)
        }

        r = courier.register_courier(payload)
        assert r.status_code == 201
        assert r.text == '{"ok":true}'

