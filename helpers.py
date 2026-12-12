import decimal
from typing import Union, Dict, Any

class CryptoFormatter:
    def __init__(self, precision: int = 8):
        self.context = decimal.Context(prec=precision)

    def sanitize_price(self, raw_value: Union[str, float, int]) -> decimal.Decimal:
        try:
            return self.context.create_decimal(str(raw_value))
        except decimal.InvalidOperation:
            return decimal.Decimal('0.0')

    def format_payload(self, ticker: str, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "symbol": ticker.upper(),
            "price": float(self.sanitize_price(data.get("price", 0))),
            "volume": float(self.sanitize_price(data.get("volume", 0))),
            "timestamp": data.get("ts", 0)
        }

def calculate_volatility(prices: list) -> float:
    if len(prices) < 2:
        return 0.0
    arr = [float(p) for p in prices]
    mean = sum(arr) / len(arr)
    variance = sum((x - mean) ** 2 for x in arr) / len(arr)
    return float(variance ** 0.5)

def hex_to_wei(hex_val: str) -> int:
    return int(hex_val, 16) if hex_val.startswith('0x') else int(hex_val)