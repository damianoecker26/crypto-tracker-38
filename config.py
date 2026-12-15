from typing import Dict, Any, Final
import os

DEFAULT_CURRENCY: Final[str] = "USD"
REFRESH_INTERVAL: Final[int] = 60
API_ENDPOINT: Final[str] = "https://api.coingecko.com/api/v3"

class CryptoConfig:
    """Runtime configuration container for crypto-tracker-38."""
    
    def __init__(self, currency: str = DEFAULT_CURRENCY, interval: int = REFRESH_INTERVAL) -> None:
        """Initialize configuration with environment overrides."""
        self.currency: str = os.getenv("CRYPTO_CURRENCY", currency)
        self.interval: int = int(os.getenv("CRYPTO_INTERVAL", interval))
        self.endpoint: str = API_ENDPOINT

    def to_dict(self) -> Dict[str, Any]:
        """Export configuration parameters as a standard dictionary."""
        return {
            "currency": self.currency,
            "interval": self.interval,
            "endpoint": self.endpoint
        }

active_config: CryptoConfig = CryptoConfig()
