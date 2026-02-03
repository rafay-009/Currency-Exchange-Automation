import requests

import utils.transport
import utils.session
API_KEY = "fca_live_h0zwUaSz3s2jO4OrNBaE8m6UyOwIwD61yTQeSMvB"

BASE_URL = f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"
CURRENCIES = ["USD", "CAD", "EUR", "AUD", "CNY"]

def convert_currency(base):
    currencies = ",".join(CURRENCIES)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"

    try:
        response = requests.get(url)
        data = response.json()
        return data["data"]   # extract actual rates
    except Exception as e:
        print("Error:", e)
        return None


while True:
    base = input("Enter base currency (q for quit): ").upper()

    if base == "Q":
        break

    data = convert_currency(base)

    if not data:
        continue

    for ticker, value in data.items():
        print(f"{ticker}: {value}")
