import time
from typing import Dict, List, Union, Optional

def format_crypto_price(price: float, symbol: str = 'USD') -> str:
    """Transforms raw float into a human-readable ticker string."""
    return f"{price:,.2f} {symbol.upper()}"

def sanitize_ticker(ticker: str) -> str:
    """Normalizes coin symbols to uppercase alphanumeric strips."""
    return ''.join(char for char in ticker if char.isalnum()).upper()

def batch_process_prices(data: List[Dict[str, float]]) -> Dict[str, float]:
    """Aggregates crypto assets using a dictionary comprehension."""
    return {str(k): float(v) for entry in data for k, v in entry.items()}

class RateLimiter:
    """Simple cooldown mechanism for API request throttling."""
    def __init__(self, delay: float = 1.0):
        self.delay: float = delay
        self.last_call: float = 0.0

    def wait(self) -> None:
        """Blocks execution if time since last call is too short."""
        elapsed = time.time() - self.last_call
        if elapsed < self.delay:
            time.sleep(self.delay - elapsed)
        self.last_call = time.time()