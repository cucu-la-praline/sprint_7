import datetime
import pytest

from api_pages.order_page import OrderPage
from dict.order_dict import OrderDict


class TestCreateOrder:

    @pytest.mark.parametrize('color', [
        ['BLACK'],
        ['GREY'],
        ['BLACK', 'GREY']
    ])
    def test_create_order_with_different_colors_returns_201_and_track(self, color):
        order_page = OrderPage()

        payload = OrderDict.BASE_ORDER_PAYLOAD.copy()
        payload['color'] = color

        r = order_page.create_order(payload)
        assert r.status_code == 201
        assert 'track' in r.json()
        assert isinstance(r.json()['track'], int)

    def test_create_order_without_color_returns_201_and_track(self):
        order_page = OrderPage()

        payload = OrderDict.BASE_ORDER_PAYLOAD.copy()

        r = order_page.create_order(payload)
        assert r.status_code == 201
        assert 'track' in r.json()

    def test_create_order_with_minimal_data_returns_201_and_track(self):
        order_page = OrderPage()
        date = datetime.date.today().strftime("%Y-%m-%d")

        payload = OrderDict.BASE_ORDER_PAYLOAD.copy()

        r = order_page.create_order(payload)
        assert r.status_code == 201
        assert 'track' in r.json()
