from api_pages.order_page import OrderPage


class TestGetOrdersList:

    def test_get_orders_list_returns_200_and_list(self):
        order_page = OrderPage()

        r = order_page.get_orders_list()
        assert r.status_code == 200
        assert isinstance(r.json()['orders'], list)

    def test_get_orders_list_with_page_and_limit_returns_correct_page(self):
        order_page = OrderPage()

        params = {'page': 1, 'limit': 10}
        r = order_page.get_orders_list(params)
        assert r.status_code == 200
        assert isinstance(r.json()['orders'], list)
