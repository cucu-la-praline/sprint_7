"""Конфигурационные константы для тестов"""

BASE_URL = 'https://qa-scooter.education-services.ru'

COURIER_ENDPOINTS = {
    'create': '/api/v1/courier',
    'login': '/api/v1/courier/login',
    'delete': '/api/v1/courier/'
}

# Эндпоинты для заказов
ORDER_ENDPOINTS = {
    'create': '/api/v1/orders',
    'get_list': '/api/v1/orders',
    'get_by_track': '/api/v1/orders/track',
    'accept': '/api/v1/orders/accept/',
    'finish': '/api/v1/orders/finish/'
}