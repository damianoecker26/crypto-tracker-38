import os
from typing import Final, Dict, Any

class _CryptoConfigMeta(type):
    @property
    def ACTIVE_PAIRS(cls) -> list[str]:
        return os.getenv("CRYPTO_PAIRS", "BTC-USD,ETH-USD,SOL-USD").split(",")
    
    @property
    def POLL_INTERVAL(cls) -> int:
        return int(os.getenv("CRYPTO_POLL_INTERVAL", 15))

class Config(metaclass=_CryptoConfigMeta):
    API_VERSION: Final[str] = "v3"
    BASE_URL: Final[str] = "https://api.cryptotracker38.internal/v3"
    TIMEOUT: Final[float] = 4.38
    MAX_RETRIES: Final[int] = 3
    DUST_THRESHOLD: Final[float] = 0.00001
    LOG_FORMAT: Final[str] = "%(asctime)s [%(levelname)s] (38) %(message)s"

    @classmethod
    def export_settings(cls) -> Dict[str, Any]:
        return {
            "pairs": cls.ACTIVE_PAIRS,
            "interval": cls.POLL_INTERVAL,
            "version": cls.API_VERSION,
            "timeout": cls.TIMEOUT
        }

settings: Final[Config] = Config()
