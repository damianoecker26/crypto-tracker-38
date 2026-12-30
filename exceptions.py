from typing import Optional, Any

class CryptoTrackerError(Exception):
    """Base exception for all crypto-tracker-38 incidents."""
    def __init__(self, message: str, payload: Optional[Any] = None) -> None:
        super().__init__(message)
        self.payload: Optional[Any] = payload

class ExchangeConnectivityError(CryptoTrackerError):
    """Raised when the external ticker stream goes dark."""
    pass

class RateLimitExceeded(CryptoTrackerError):
    """Raised when the exchange API starts throwing 429s."""
    def __init__(self, retry_after: int) -> None:
        super().__init__(f"Cooldown active: {retry_after}s remaining")
        self.retry_after: int = retry_after

class MalformedPayloadError(CryptoTrackerError):
    """Raised when the data schema is alien and unrecognizable."""
    def __init__(self, raw_data: Any) -> None:
        super().__init__("Incoming frame structure is invalid", payload=raw_data)

class AuthenticationFailure(CryptoTrackerError):
    """Raised when our keys are rejected by the provider."""
    pass