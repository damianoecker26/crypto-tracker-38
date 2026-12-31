import re

class CryptoSymbolValidator:
    __slots__ = ('_pattern',)

    def __init__(self):
        self._pattern = re.compile(r'^[A-Z0-9_-]{2,15}$')

    def __call__(self, symbol: str) -> bool:
        if not isinstance(symbol, str):
            return False
        return bool(self._pattern.match(symbol.strip().upper()))

class PriceRangeValidator:
    __slots__ = ('_min_val', '_max_val')

    def __init__(self, min_val: float = 0.0, max_val: float = 1e9):
        self._min_val = min_val
        self._max_val = max_val

    def __call__(self, price: float) -> bool:
        try:
            val = float(price)
        except (TypeError, ValueError):
            return False
        return self._min_val <= val <= self._max_val

validate_symbol = CryptoSymbolValidator()
validate_price = PriceRangeValidator()

def sanitize_payload(data: dict) -> dict:
    return {k.lower(): v for k, v in data.items() if v is not None}
