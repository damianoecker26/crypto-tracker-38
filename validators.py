import re
from typing import Any, Dict

class CryptoValidator:
    PATTERN_COIN = re.compile(r'^[A-Z]{3,5}$')
    
    def __init__(self, settings: Dict[str, Any]):
        self.min_vol = settings.get('min_vol', 0.0)
        self.blacklist = set(settings.get('blacklist', []))

    def validate_ticker(self, ticker: str) -> bool:
        if not self.PATTERN_COIN.match(ticker):
            return False
        if ticker in self.blacklist:
            return False
        return True

    def validate_volume(self, volume: float) -> bool:
        return volume >= self.min_vol

    @staticmethod
    def sanitize_input(data: str) -> str:
        return str(data).strip().upper()

    def process_validation_chain(self, data: Dict[str, Any]) -> bool:
        ticker = self.sanitize_input(data.get('symbol', ''))
        volume = float(data.get('vol', 0.0))
        
        checks = [
            self.validate_ticker(ticker),
            self.validate_volume(volume)
        ]
        
        return all(checks)

def create_validator(config: Dict[str, Any]) -> CryptoValidator:
    return CryptoValidator(config)