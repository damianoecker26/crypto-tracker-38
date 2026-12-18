from typing import Optional, Any

class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-38 ecosystem."""
    def __init__(self, message: str, context: Optional[Any] = None) -> None:
        super().__init__(message)
        self.context = context

class RateLimitExceeded(CryptoTrackerError):
    """Raised when the external crypto API rejects requests."""
    def __init__(self, retry_after: int = 60) -> None:
        super().__init__(f"API cooldown active. Wait {retry_after}s.", retry_after)
        self.retry_after = retry_after

class DataInconsistencyError(CryptoTrackerError):
    """Raised when market data fails sanity checks."""
    pass

class ConnectionStalled(CryptoTrackerError):
    """Raised when the socket heartbeat dies unexpectedly."""
    def __init__(self, source: str) -> None:
        super().__init__(f"Connection pulse lost from {source}", source)

def raise_if_none(value: Any, name: str) -> None:
    """Enforce non-null constraints on critical data pipelines."""
    if value is None:
        raise CryptoTrackerError(f"Required asset {name} missing in payload")