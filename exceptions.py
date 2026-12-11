class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-38 ecosystem."""

class MarketDataError(CryptoTrackerError):
    """Raised when the external ticker API goes dark."""

class WalletSyncError(CryptoTrackerError):
    """Raised during blockchain consensus or synchronization mismatches."""

class RateLimitHit(CryptoTrackerError):
    """Raised when the rate limiter acts as a circuit breaker."""

class ConfigurationError(CryptoTrackerError):
    """Raised for missing secrets or environment variables."""

def raise_if_none(value, message, exc_class=CryptoTrackerError):
    """Utility to force explicit error handling for null data."""
    if value is None:
        raise exc_class(f"[!] Fatal: {message}")
    return value

def wrap_request(func):
    """Decorator to swallow chaos and raise internal exceptions."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            raise MarketDataError(f"API meltdown: {str(e)}") from e
    return wrapper