import requests


class ApiBase:

    def __init__(self):
        self.base_url = 'https://qa-scooter.education-services.ru'

    def req_get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, params=params)
        return response

    def req_post(self, endpoint, data):
        url = f"{self.base_url}{endpoint}"
        response = requests.post(url, data=data)
        return response

    def req_post_json(self, endpoint, json_data):
        url = f"{self.base_url}{endpoint}"
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=json_data, headers=headers)
        return response

    def req_delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        headers = {'Content-Type': 'application/json'}
        response = requests.delete(url, headers=headers)
        return response
