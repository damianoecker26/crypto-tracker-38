from typing import Any, Dict

class CryptoInputValidationError(ValueError):
    pass

def validate_ticker(ticker: Any) -> str:
    if not isinstance(ticker, str) or not ticker.isalnum():
        raise CryptoInputValidationError(f"Invalid ticker format: {ticker}")
    return ticker.upper()

def validate_price(price: Any) -> float:
    try:
        val = float(price)
    except (TypeError, ValueError) as err:
        raise CryptoInputValidationError(f"Price must be numeric: {price}") from err
    if val < 0:
        raise CryptoInputValidationError(f"Price cannot be negative: {val}")
    return val

def validate_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(data, dict):
        raise CryptoInputValidationError("Payload must be a dictionary")
    
    required = {"ticker": validate_ticker, "price": validate_price}
    sanitized = {}
    
    for key, validator in required.items():
        if key not in data:
            raise CryptoInputValidationError(f"Missing required field: {key}")
        sanitized[key] = validator(data[key])
        
    return sanitized
