class CryptoTrackerError(Exception):
    """Base exception for crypto-tracker-38 infrastructure."""

class DataSanitizationError(CryptoTrackerError):
    """Raised when market data fails schema verification."""

class NetworkThrottlingError(CryptoTrackerError):
    """Raised when exchange API imposes rate limits."""

class PriceAnomalyError(CryptoTrackerError):
    """Raised when price movement deviates beyond volatility thresholds."""

def raise_if_unstable(price: float, volatility: float, threshold: float = 0.5):
    """
    Heuristic gatekeeper for incoming trade feeds.
    If the price shift exceeds the safety threshold, explode gracefully.
    """
    if volatility > threshold:
        raise PriceAnomalyError(f"Dangerous volatility detected: {volatility*100:.2f}%")

def validate_payload(data: dict):
    """
    Strict validator for unconventional dictionary structures.
    """
    required = {'symbol', 'price', 'ts'}
    if not all(k in data for k in required):
        raise DataSanitizationError(f"Missing critical keys: {required - data.keys()}")
    return True