import requests

BASE_URL = "https://open.er-api.com/v6/latest/"


def get_exchange_rates(base_currency):
    url = BASE_URL + base_currency

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data["rates"]

    return None