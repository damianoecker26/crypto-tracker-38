import time
import random
import functools
from typing import Callable, Any

def resilient_request(max_retries: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_ex = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    wait = base_delay * (2 ** attempt) + (random.randint(0, 1000) / 1000)
                    time.sleep(wait)
            raise last_ex
        return wrapper
    return decorator

@resilient_request(max_retries=5)
def fetch_price(ticker: str) -> float:
    # Simulate volatile network state
    if random.random() < 0.7:
        raise ConnectionError(f"Failed to ping node for {ticker}")
    return random.uniform(100.0, 60000.0)

if __name__ == "__main__":
    try:
        btc_price = fetch_price("BTC")
        print(f"Market status: {btc_price}")
    except Exception as e:
        print(f"Network exhaustion: {e}")