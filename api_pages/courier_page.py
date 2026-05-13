import random
import string
import allure

from api_pages.base_page import ApiBase
from config import COURIER_ENDPOINTS
from dict.courier_dict import CourierDict


class CourierPage(ApiBase):

    def __init__(self):
        super().__init__()
        self.courier_dict = CourierDict()
        self.courier_id = None
        self.end_create_courier = COURIER_ENDPOINTS['create']
        self.end_login_courier = COURIER_ENDPOINTS['login']
        self.end_delete_courier = COURIER_ENDPOINTS['delete']

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    @allure.step('Регистрация курьера')
    def register_courier(self, payload: dict = None):

        if not payload:
            login = self.generate_random_string(10)
            password = self.generate_random_string(10)
            first_name = self.generate_random_string(10)
            payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }
            self.courier_dict = CourierDict(login, password, first_name)

        response = self.req_post(endpoint=self.end_create_courier, data=payload)
        return response

    @allure.step('Авторизация курьера')
    def login_courier(self, payload: dict = None):

        if not payload and self.courier_dict:
            payload = {
                "login": self.courier_dict.login,
                "password": self.courier_dict.password
            }

        response = self.req_post(endpoint=self.end_login_courier, data=payload)
        return response

    @allure.step('Удаление курьера по ID')
    def delete_courier(self, courier_id: str = None):
        if not courier_id and self.courier_id:
            courier_id = self.courier_id

        if not courier_id:
            raise ValueError("Courier ID is required for deletion")

        endpoint = f"{self.end_create_courier}{courier_id}"
        response = self.req_delete(endpoint)
        return response
