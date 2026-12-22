import time
import random
import functools
from typing import Callable, Any

def retry_on_failure(max_attempts: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise e
                    
                    # Exponential backoff with jitter for crypto APIs
                    jitter = random.uniform(0, 0.1 * base_delay)
                    sleep_time = (base_delay * (2 ** (attempts - 1))) + jitter
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

def fetch_ticker_data(url: str):
    # Simulated network call
    if random.random() < 0.7:
        raise ConnectionError("Exchange rate limit triggered")
    return {"symbol": "BTC", "price": 65000.0}