"""HTTP client for the ExchangeRate-API open endpoint."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any
import requests

BASE_URL = "https://open.er-api.com/v6/latest/"
TIMEOUT_SECONDS = 10

class ExchangeRateError(RuntimeError):
    """Raised for network, HTTP, or provider errors."""

def get_exchange_rates(base_currency: str) -> dict[str, float]:
    """Return the provider's latest rates, keyed by ISO currency code."""
    code = base_currency.strip().upper()
    if len(code) != 3 or not code.isalpha():
        raise ValueError("Currency codes must be three letters.")
    try:
        response = requests.get(f"{BASE_URL}{code}", timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
        payload: dict[str, Any] = response.json()
    except requests.RequestException as exc:
        raise ExchangeRateError("Could not reach the exchange-rate service.") from exc
    except ValueError as exc:
        raise ExchangeRateError("The service returned invalid data.") from exc
    if payload.get("result") != "success" or not isinstance(payload.get("rates"), dict):
        detail = payload.get("error-type", "The provider rejected this currency.")
        raise ExchangeRateError(str(detail).replace("-", " ").capitalize())
    rates = {key: float(value) for key, value in payload["rates"].items() if isinstance(key, str) and isinstance(value, (int, float))}
    if code not in rates:
        raise ExchangeRateError(f"No rates were returned for {code}.")
    return rates

def fetched_at_utc() -> str:
    """Return a display-friendly timestamp for the successful fetch."""
    return datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")
