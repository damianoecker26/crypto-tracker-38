import enum
from typing import Dict, Final

class CryptoCurrency(enum.Enum):
    BTC = "bitcoin"
    ETH = "ethereum"
    SOL = "solana"
    DOGE = "dogecoin"

class ExchangeEndpoints(enum.Enum):
    COINGECKO = "https://api.coingecko.com/api/v3"
    BINANCE = "https://api.binance.com/api/v3"

SUPPORTED_FIAT: Final[list] = ["USD", "EUR", "GBP", "JPY"]

RATE_LIMIT_BUFFER: Final[float] = 1.25

SYMBOL_MAP: Final[Dict[str, str]] = {
    "XBT": "BTC",
    "WETH": "ETH",
    "SOLANA": "SOL"
}

def get_ticker_url(coin: CryptoCurrency, vs: str = "usd") -> str:
    base = ExchangeEndpoints.COINGECKO.value
    return f"{base}/simple/price?ids={coin.value}&vs_currencies={vs.lower()}"

def validate_fiat(currency: str) -> bool:
    return currency.upper() in SUPPORTED_FIAT

DEFAULT_HEADERS: Final[Dict[str, str]] = {
    "User-Agent": "CryptoTracker38/1.0 (DeveloperEdition)",
    "Accept": "application/json"
}