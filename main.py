def convert_currency(amount, from_currency, to_currency, rates):
    if from_currency not in rates or to_currency not in rates:
        return None

    amount_in_inr = amount * rates[from_currency]
    converted = amount_in_inr / rates[to_currency]
    return converted


exchange_rates = {
    "USD": 86.0,
    "EUR": 101.5,
    "GBP": 117.2,
    "JPY": 0.58,
    "INR": 1.0
}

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

result = convert_currency(
    amount,
    from_currency,
    to_currency,
    exchange_rates
)

if result is None:
    print("Unsupported currency.")
else:
    print(f"\n{amount} {from_currency} = {result:.2f} {to_currency}")