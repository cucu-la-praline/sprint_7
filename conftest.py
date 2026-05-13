import pytest
from api_pages.courier_page import CourierPage


@pytest.fixture
def delete_courier():
    """Фикстура для очистки курьеров после тестов"""
    courier = CourierPage()
    created_couriers = []

    yield courier, created_couriers

    # После теста удаляем всех созданных курьеров
    for payload in created_couriers:
        try:
            login_response = courier.login_courier(payload)
            if login_response.status_code == 200:
                courier_id = login_response.json().get('id')
                courier.delete_courier(courier_id)
        except:
            pass


@pytest.fixture
def courier_with_payload():
    """
    Универсальная фикстура, которая создает курьера с заданным payload.
    Если payload не передан, создает случайного курьера.
    """
    courier = CourierPage()
    register_response = courier.register_courier()

    payload = {
        "login": courier.courier_dict.login,
        "password": courier.courier_dict.password,
        "firstName": courier.courier_dict.first_name
    }

    assert register_response.status_code == 201, "Не удалось создать курьера"

    # Получаем ID для удаления
    login_response = courier.login_courier(payload)
    if login_response.status_code == 200:
        courier.courier_id = login_response.json().get('id')

    yield courier, payload

    # Удаляем курьера
    if courier.courier_id:
        courier.delete_courier(courier.courier_id)