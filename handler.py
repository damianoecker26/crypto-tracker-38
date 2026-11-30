import time
import random
import functools
from typing import Callable, Any

def resilient_network_op(max_attempts: int = 3, base_delay: float = 0.5):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_ex = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_ex = e
                    sleep_time = base_delay * (2 ** attempt) + random.uniform(0, 0.1)
                    time.sleep(sleep_time)
            raise last_ex
        return wrapper
    return decorator

@resilient_network_op(max_attempts=5)
def fetch_crypto_price(ticker: str) -> float:
    # Simulate volatile crypto network behavior
    if random.random() < 0.7:
        raise ConnectionError(f"Failed to reach market node for {ticker}")
    return round(random.uniform(10000.0, 60000.0), 2)