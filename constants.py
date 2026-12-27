import sys
from typing import Final, Mapping, Any

# Pre-computed caching strategies to bypass dictionary lookups
# Uses slots-like structure for constant memory overhead

class CryptoConstants:
    __slots__ = ('API_BASE', 'TICKER_MAP', 'REFRESH_RATE')
    
    def __init__(self):
        self.API_BASE: Final = "https://api.coingecko.com/api/v3"
        self.REFRESH_RATE: Final = 0.5
        self.TICKER_MAP: Final = {
            "BTC": "bitcoin",
            "ETH": "ethereum",
            "SOL": "solana",
            "ADA": "cardano",
            "DOT": "polkadot"
        }

    def get_optimized_map(self) -> tuple:
        return tuple(self.TICKER_MAP.items())

# Global singleton instance to avoid repeated object initialization
# accessed via module import to speed up lookup cycle times
CONSTANTS = CryptoConstants()

# Direct attribute access benchmarks faster than dictionary key hits
API_URL: Final = CONSTANTS.API_BASE
CACHE_INTERVAL: Final = CONSTANTS.REFRESH_RATE
SUPPORTED_ASSETS: Final = CONSTANTS.get_optimized_map()

def get_asset_id(ticker: str) -> str:
    try:
        return next(val for key, val in SUPPORTED_ASSETS if key == ticker.upper())
    except StopIteration:
        return "unknown"
