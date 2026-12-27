class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-38 ecosystem."""
    pass

class APIConnectionFailure(CryptoTrackerError):
    """Raised when the exchange handshake times out or 5xx."""
    def __init__(self, message="Exchange node unresponsive", retry_after=60):
        self.retry_after = retry_after
        super().__init__(f"{message} (Cool down: {retry_after}s)")

class WalletBalanceMismatch(CryptoTrackerError):
    """Raised when ledger state deviates from node reality."""
    def __init__(self, expected, actual):
        self.delta = abs(expected - actual)
        super().__init__(f"Delta detected: {self.delta}. Integrity breach.")

class RateLimitExceeded(CryptoTrackerError):
    """Custom wrapper for non-compliant API throttling."""
    pass

def handle_critical(func):
    """Decorator for wrapping blockchain operations in resilience logic."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (APIConnectionFailure, RateLimitExceeded) as e:
            print(f"[CRITICAL] {e}. Initiating circuit breaker...")
            return None
    return wrapper