import allure

from api_pages.base_page import ApiBase
from config import ORDER_ENDPOINTS


class OrderPage(ApiBase):

    def __init__(self):
        super().__init__()
        self.end_create_order = ORDER_ENDPOINTS['create']

    @allure.step('Создание заказа')
    def create_order(self, payload: dict):
        """Создание заказа - не требует авторизации"""
        # Пробуем разные варианты передачи данных
        response = self.req_post_json(endpoint=self.end_create_order, json_data=payload)
        return response

    @allure.step('Получение списка заказов')
    def get_orders_list(self, params: dict = None):
        if params:
            response = self.req_get(endpoint=self.end_create_order, params=params)
        else:
            response = self.req_get(endpoint=self.end_create_order)
        return response
