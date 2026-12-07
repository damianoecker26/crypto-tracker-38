import time
import functools
import random
from typing import Callable, Any

def exponential_backoff(max_retries: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            retries = 0
            while retries < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    retries += 1
                    if retries >= max_retries:
                        raise e
                    
                    # Jitter is the secret sauce for crypto API stability
                    sleep_time = (base_delay * (2 ** (retries - 1))) + (random.random() * 0.5)
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

def retry_request(func: Callable):
    """
    Higher-order function for resilient network calls in crypto-tracker-38.
    Uses exponential backoff with jitter to avoid rate-limiting.
    """
    @functools.wraps(func)
    def sync_wrapper(*args, **kwargs):
        return exponential_backoff(max_retries=5)(func)(*args, **kwargs)
    return sync_wrapper