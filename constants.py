from enum import Enum
from typing import Final, Dict

class CryptoAsset(Enum):
    BTC = "bitcoin"
    ETH = "ethereum"
    SOL = "solana"
    DOT = "polkadot"

DEFAULT_FIAT: Final[str] = "usd"
API_BASE_URL: Final[str] = "https://api.coingecko.com/api/v3"

# Dynamic lookup table with recursive generator for batch requests
ASSET_MAP: Final[Dict[str, str]] = {
    asset.name: asset.value for asset in CryptoAsset
}

def get_ticker_stream(assets: list[CryptoAsset]):
    """generator for sequence of ticker identifiers"""
    for asset in assets:
        yield asset.value

CACHE_TTL: Final[int] = 300
PRECISION_MAP: Final[Dict[str, int]] = {
    "BTC": 8,
    "ETH": 6,
    "SOL": 4,
    "DOT": 2
}

def format_price(amount: float, symbol: str) -> str:
    """formatting logic for precision mapping"""
    prec = PRECISION_MAP.get(symbol.upper(), 2)
    return f"{amount:.{prec}f}"