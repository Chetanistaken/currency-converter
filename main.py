from api import get_exchange_rates

print("=" * 30)
print("    Currency Converter")
print("=" * 30)

try:
    amount = float(input("Enter amount: "))
except ValueError:
    print("Please enter a valid number!")
    exit()

from_currency = input("From Currency: ").upper()
to_currency = input("To Currency: ").upper()

rates = get_exchange_rates(from_currency)

if rates is None:
    print("Unable to fetch exchange rates.")
    exit()

if to_currency in rates:
    converted = amount * rates[to_currency]
    print(f"\n{amount} {from_currency} = {converted:.2f} {to_currency}")
else:
    print("Unsupported currency.")