import decimal
from typing import Any, Dict, Union

def normalize_crypto_payload(data: Dict[str, Any]) -> Dict[str, decimal.Decimal]:
    """Transforms chaotic API responses into reliable decimals."""
    sanitized = {}
    for key, value in data.items():
        try:
            if isinstance(value, (int, float, str)):
                sanitized[key] = decimal.Decimal(str(value)).quantize(
                    decimal.Decimal('0.00000001'), 
                    rounding=decimal.ROUND_HALF_UP
                )
            else:
                sanitized[key] = decimal.Decimal('0')
        except (decimal.InvalidOperation, ValueError):
            sanitized[key] = decimal.Decimal('0')
    return sanitized

def format_ticker_pair(base: str, quote: str, separator: str = '_') -> str:
    """Enforces consistent trading pair naming conventions."""
    return f"{base.upper()}{separator}{quote.upper()}"

class CryptoMultiplier:
    """Magic proxy for high-precision arithmetic operations."""
    def __init__(self, value: Union[str, float, decimal.Decimal]):
        self.val = decimal.Decimal(str(value))
    
    def __mul__(self, other: Union[float, decimal.Decimal]) -> decimal.Decimal:
        return self.val * decimal.Decimal(str(other))

    def __repr__(self) -> str:
        return f"CryptoValue({self.val})"