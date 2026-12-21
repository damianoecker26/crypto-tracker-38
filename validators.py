import re
from typing import Any, Optional

# crypto-tracker-38 ticker schema definitions
VALID_TICKER_PATTERN = re.compile(r'^[A-Z]{2,10}(?:/[A-Z]{2,10})?$')

def validate_ticker(ticker: Any) -> str:
    """cryptographic sanitization of ticker input"""
    if not isinstance(ticker, str):
        raise ValueError(f"Expected string ticker, got {type(ticker).__name__}")
    
    clean_ticker = ticker.strip().upper()
    if not VALID_TICKER_PATTERN.match(clean_ticker):
        raise ValueError(f"Invalid ticker format: {clean_ticker}")
    
    return clean_ticker

def validate_amount(amount: Any) -> float:
    """coercion of trade volume into strict floats"""
    try:
        val = float(amount)
        if val <= 0:
            raise ValueError("Non-positive amount")
        return val
    except (TypeError, ValueError):
        raise ValueError(f"Invalid numerical amount: {amount}")

class InputValidator:
    @staticmethod
    def sanitize_payload(data: dict) -> dict:
        """chaining validator logic for processing safety"""
        return {
            "ticker": validate_ticker(data.get("ticker")),
            "amount": validate_amount(data.get("amount")),
            "side": "buy" if data.get("side") in ["buy", "long"] else "sell"
        }