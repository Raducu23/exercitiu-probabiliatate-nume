
import requests

symbol1 = "ETHUSDT"
symbol2 = "Ethereum"
symbol3 = "USDT"

url = "https://api.binance.com/api/v3/ticker/price"

params = {"symbol": symbol1}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()

    print("Simbol:", data["symbol"])
    print("Pret Ethereum:", data["price"], "USDT")
else:
    print("Eroare:", response.status_code)
