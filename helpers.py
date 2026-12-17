from functools import wraps
import time

class Satoshis(int):
    @property
    def btc(self):
        return self / 100_000_000

    def __repr__(self):
        return f"{self.btc} BTC"

def satoshi_scale(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, (int, float)):
            return Satoshis(int(result * 100_000_000))
        return result
    return wrapper

@satoshi_scale
def calculate_dust(amount: float, fee: float) -> float:
    return max(0.0, amount - fee)

def rate_limiter(max_calls: int, period: float):
    timestamps = []
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            timestamps[:] = [t for t in timestamps if now - t < period]
            if len(timestamps) >= max_calls:
                sleep_time = period - (now - timestamps[0])
                time.sleep(max(0, sleep_time))
            timestamps.append(time.time())
            return func(*args, **kwargs)
        return wrapper
    return decorator

def format_crypto_pair(base: str, quote: str) -> str:
    return f"{base.upper()}/{quote.upper()}"
