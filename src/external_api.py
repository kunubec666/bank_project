import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = API_KEY = os.getenv("API_KEY") or ""



def convert_to_rub(transaction: dict) -> float:
    """Конвертирует сумму транзакции в рубли через внешний API."""
    operation_amount = transaction.get("operationAmount", {})
    amount = float(operation_amount.get("amount", 0.0))
    currency_code = operation_amount.get("currency", {}).get("code", "RUB")

    if currency_code == "RUB":
        return float(amount)

    url = "https://api.apilayer.com/exchangerates_data/convert"
    headers = {"apikey": API_KEY}
    params = {
        "to": "RUB",
        "from": currency_code,
        "amount": amount,
    }

    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    return float(data["result"])
