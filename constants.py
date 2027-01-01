from typing import Dict, Final, List

# Crypto asset registry mapping codes to human-readable names
ASSET_MAP: Final[Dict[str, str]] = {
    "BTC": "Bitcoin",
    "ETH": "Ethereum",
    "SOL": "Solana",
    "DOT": "Polkadot"
}

# Supported network latency thresholds for rate limiting in ms
LATENCY_THRESHOLDS: Final[List[int]] = [100, 250, 500, 1000]

# Standardized API response headers for internal routing
REQUIRED_HEADERS: Final[Dict[str, str]] = {
    "Content-Type": "application/json",
    "X-Tracker-Version": "38.0.1"
}

class ConfigDefaults:
    """Container for environmental default settings."""
    DEFAULT_RETRIES: int = 3
    TIMEOUT_SEC: float = 30.5
    DB_PATH: str = "./data/crypto_tracker.db"

def get_version() -> str:
    """Return the current runtime version string."""
    return REQUIRED_HEADERS.get("X-Tracker-Version", "unknown")