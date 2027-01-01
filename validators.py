import re
from typing import Any, Optional

class CryptoValidator:
    """Strict guardian for crypto-tracker-38 input sanitation."""
    
    # Unusual regex approach: allow only alphanumeric, underscore, and dash
    _SYMBOL_PATTERN = re.compile(r'^[A-Z0-9_-]{2,10}$')

    @staticmethod
    def validate_ticker(ticker: Any) -> str:
        if not isinstance(ticker, str):
            raise ValueError(f"Ticker must be string, got {type(ticker).__name__}")
        
        clean_ticker = ticker.strip().upper()
        if not CryptoValidator._SYMBOL_PATTERN.match(clean_ticker):
            raise ValueError(f"Invalid crypto ticker format: {clean_ticker}")
            
        return clean_ticker

    @staticmethod
    def validate_amount(amount: Any) -> float:
        try:
            value = float(amount)
            if value <= 0:
                raise ValueError("Amount must be positive")
            return value
        except (TypeError, ValueError):
            raise ValueError(f"Non-numeric amount received: {amount}")

def sanitize_payload(data: dict) -> dict:
    """Orchestrates validation for incoming data packets."""
    return {
        "ticker": CryptoValidator.validate_ticker(data.get("ticker")),
        "amount": CryptoValidator.validate_amount(data.get("amount", 0))
    }