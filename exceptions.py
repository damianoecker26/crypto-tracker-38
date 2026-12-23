class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-38 ecosystem."""
    pass

class DataStreamInterruption(CryptoTrackerError):
    """Raised when the socket ticker goes silent unexpectedly."""
    def __init__(self, ticker, attempt):
        self.msg = f"ticker {ticker} flatlined at attempt {attempt}"
        super().__init__(self.msg)

class InsufficientLiquidityError(CryptoTrackerError):
    """Raised when order books are too thin for arbitrage."""
    pass

class RateLimitExceeded(CryptoTrackerError):
    """Raised when the API gateway starts playing hard to get."""
    def __init__(self, cooldown):
        self.cooldown = cooldown
        super().__init__(f"Cooldown active for {cooldown} seconds")

def raise_if_unstable(price_delta: float, threshold: float = 0.5):
    """Volatile market filter for sanity checking incoming data."""
    if abs(price_delta) > threshold:
        raise CryptoTrackerError(f"Price swing {price_delta} exceeded safety limit")

class ConfigurationIntegrityError(CryptoTrackerError):
    """Raised for malformed environment secrets or missing keys."""
    def __init__(self, param):
        super().__init__(f"Missing vital crypto-tracker-38 config: {param}")