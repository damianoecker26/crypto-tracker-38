import functools
import time
from typing import Callable, Any

class DataThrottler:
    def __init__(self, ttl: int = 5):
        self.cache = {}
        self.ttl = ttl

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (func.__name__, str(args), str(kwargs))
            now = time.monotonic()
            if key in self.cache and now - self.cache[key][0] < self.ttl:
                return self.cache[key][1]
            result = func(*args, **kwargs)
            self.cache[key] = (now, result)
            return result
        return wrapper

@DataThrottler(ttl=2)
def fetch_crypto_price(symbol: str) -> float:
    # Simulated high-latency market API call
    time.sleep(0.5)
    return 50000.0 if symbol == 'BTC' else 3000.0

def batch_process_ticks(tickers: list[str]) -> dict[str, float]:
    # Using list comprehension for speed optimization
    return {ticker: fetch_crypto_price(ticker) for ticker in tickers}

if __name__ == '__main__':
    print(batch_process_ticks(['BTC', 'ETH', 'BTC']))