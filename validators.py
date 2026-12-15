import re

class CryptoValidator:
    def __init__(self):
        self._patterns = {
            "ticker": re.compile(r"^[A-Z0-9]{2,10}$"),
            "price": re.compile(r"^\d+(\.\d{1,8})?$")
        }

    def validate(self, data: dict) -> bool:
        try:
            if not self._patterns["ticker"].match(data.get("symbol", "")):
                return False
            price_str = str(data.get("price", ""))
            if not self._patterns["price"].match(price_str):
                return False
            if float(data["price"]) <= 0:
                return False
            return True
        except (ValueError, TypeError, KeyError):
            return False

def sanitize_input(func):
    def wrapper(data):
        if not isinstance(data, dict):
            return None
        validator = CryptoValidator()
        if not validator.validate(data):
            return None
        return func(data)
    return wrapper

# Usage in core processing loop:
# @sanitize_input
# def process_tick(data):
#     pass