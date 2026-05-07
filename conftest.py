import pytest
from api_pages.courier_page import CourierPage


@pytest.fixture
def courier_fixture():
    """Фикстура создает курьера и автоматически удаляет его после теста"""
    courier = CourierPage()

    register_response = courier.register_courier()

    if register_response.status_code != 201:
        pytest.fail(f"Не получилось создать курьера: {register_response.text}")

    # Получаем ID курьера через логин
    login_response = courier.login_courier()
    if login_response.status_code == 200:
        courier.courier_id = login_response.json().get('id')

    yield courier

    # Удаляем курьера после теста
    if courier.courier_id:
        delete_response = courier.delete_courier(courier.courier_id)
        if delete_response.status_code == 200:
            print(f"Курьер {courier.courier_id} успешно удален")
        else:
            print(f"Не получилось удалить курьера {courier.courier_id}")
    else:
        print(f"Отсутствует id курьера")
