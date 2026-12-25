"""Command-line entry point for Currency Converter."""
from decimal import Decimal, InvalidOperation
from api import ExchangeRateError, get_exchange_rates

def main() -> int:
    print("=" * 30 + "\n    Currency Converter\n" + "=" * 30)
    try:
        amount = Decimal(input("Enter amount: ").strip())
    except (InvalidOperation, ValueError):
        print("Please enter a valid amount.")
        return 1
    if not amount.is_finite() or amount < 0:
        print("Amount must be a finite, non-negative number.")
        return 1
    source = input("From currency (e.g. USD): ").strip().upper()
    target = input("To currency (e.g. INR): ").strip().upper()
    try:
        rate = get_exchange_rates(source).get(target)
    except (ExchangeRateError, ValueError) as exc:
        print(f"Unable to fetch exchange rates: {exc}")
        return 1
    if rate is None:
        print(f"Unsupported currency: {target}")
        return 1
    converted = amount * Decimal(str(rate))
    print(f"\n{amount:,.2f} {source} = {converted:,.2f} {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
