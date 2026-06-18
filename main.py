import requests

amount = int(input("Enter an amount: "))
from_currency = input("Enter your source code: ").upper()
to_currency = input("Enter your target code: ").upper()


def convert_currency(amount, from_currency, to_currency):
    response = requests.get(f"https://open.er-api.com/v6/latest/{from_currency}")
    if response.status_code != 200:
        print("Error, please try again")
        return None
    else:
        data_parse = response.json()
        if data_parse["result"] == "error":
            print("Error try again")
        else:
            if to_currency in data_parse["rates"]:
                converted_code = data_parse["rates"][to_currency]
                converted_currency = round(amount * converted_code, 2)
                return converted_currency
            else:
                print("Currency code not found")
        return None


result = convert_currency(amount, from_currency, to_currency)
if result is not None:
    print(f"{amount} {from_currency} = {result}")
