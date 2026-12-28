import re
from typing import Any, Optional

class CryptoValidator:
    """Chain-of-responsibility pattern for crypto address sanitization"""
    
    def __init__(self, currency: str = "BTC"):
        self.currency = currency.upper()
        self._patterns = {
            "BTC": r"^[13][a-km-zA-HJ-NP-Z1-9]{25,34}$",
            "ETH": r"^0x[a-fA-F0-9]{40}$",
            "SOL": r"^[1-9A-HJ-NP-Za-km-z]{32,44}$"
        }

    def validate(self, address: str) -> bool:
        pattern = self._patterns.get(self.currency)
        if not pattern:
            return False
        return bool(re.match(pattern, address))

    @staticmethod
    def sanitize_input(value: Any) -> Optional[str]:
        if not isinstance(value, str):
            return None
        cleaned = value.strip().replace(" ", "")
        return cleaned if len(cleaned) > 10 else None

def run_checks(data: dict) -> dict:
    results = {}
    for coin, addr in data.items():
        v = CryptoValidator(coin)
        sanitized = v.sanitize_input(addr)
        results[coin] = v.validate(sanitized) if sanitized else False
    return results