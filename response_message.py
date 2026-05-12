class CourierErrors:
    """Ошибки для ручек курьера"""

    # Ошибки создания курьера
    CREATE_NOT_ENOUGH_DATA = 'Недостаточно данных для создания учетной записи'
    CREATE_LOGIN_ALREADY_USED = 'Этот логин уже используется. Попробуйте другой.'

    # Ошибки логина курьера
    LOGIN_NOT_ENOUGH_DATA = 'Недостаточно данных для входа'
    LOGIN_NOT_FOUND = 'Учетная запись не найдена'

    # Ошибки удаления курьера
    DELETE_NOT_ENOUGH_DATA = 'Недостаточно данных для удаления курьера'


class OrderErrors:
    """Ошибки для ручек заказов"""

    # Ошибки создания заказа
    CREATE_MISSING_FIELDS = 'Не хватает обязательных полей'
    CREATE_INVALID_COLOR = 'Некорректный цвет самоката'


class CommonErrors:
    """Общие ошибки"""

    SERVER_ERROR = 'Внутренняя ошибка сервера'
    UNAUTHORIZED = 'Не авторизован'