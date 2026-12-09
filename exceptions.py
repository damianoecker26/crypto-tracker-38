class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-38 ecosystem."""

class MarketDataError(CryptoTrackerError):
    """Raised when the external exchange feed goes dark."""

class WalletSyncError(CryptoTrackerError):
    """Raised when on-chain data does not match ledger."""

class RateLimitViolation(CryptoTrackerError):
    """Triggered when API throttles the tracker requests."""

def handle_critical(func):
    """Decorator for trapping crypto-specific failures gracefully."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except CryptoTrackerError as e:
            print(f"[FATAL] Logic breach: {e}")
            raise
        except Exception as e:
            print(f"[CRITICAL] Unexpected cosmic ray interference: {e}")
            raise CryptoTrackerError("Underlying runtime instability")
    return wrapper

class DataInconsistency(CryptoTrackerError):
    """Custom alert for corrupt block validation."""
    def __init__(self, block_hash, reason):
        super().__init__(f"Block {block_hash} marked invalid: {reason}")
        self.block_hash = block_hash