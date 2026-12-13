class CryptoValidationError(ValueError):
    pass

def validate_ticker(ticker: str) -> str:
    if not isinstance(ticker, str):
        raise CryptoValidationError("Ticker must be a string")
    cleaned = ticker.strip().upper()
    if not cleaned.isalnum() or not (2 <= len(cleaned) <= 10):
        raise CryptoValidationError(f"Invalid ticker format: {ticker}")
    return cleaned

def validate_price(price: float) -> float:
    try:
        val = float(price)
    except (TypeError, ValueError) as err:
        raise CryptoValidationError(f"Price must be numeric: {price}") from err
    if val < 0.0:
        raise CryptoValidationError("Price cannot be negative")
    return val

def sanitize_payload(data: dict) -> dict:
    if not isinstance(data, dict):
        raise CryptoValidationError("Payload must be a dictionary")
    ticker_raw = data.get("ticker")
    price_raw = data.get("price")
    if ticker_raw is None or price_raw is None:
        raise CryptoValidationError("Missing required fields: ticker and/or price")
    return {
        "ticker": validate_ticker(ticker_raw),
        "price": validate_price(price_raw)
    }
