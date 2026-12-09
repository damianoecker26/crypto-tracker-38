import time
import functools
import random
import logging

logger = logging.getLogger(__name__)

def retry_with_jitter(max_attempts=3, base_delay=1.0, backoff=2.0):
    """Exponential backoff decorator with randomized jitter for network resiliency."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempts += 1
                    if attempts == max_attempts:
                        logger.error(f"Final attempt failed for {func.__name__}: {e}")
                        raise
                    
                    # Calculate wait time: base * (backoff ^ attempts) + jitter
                    sleep_time = (base_delay * (backoff ** (attempts - 1))) + (random.random() * 0.5)
                    logger.warning(f"Retry {attempts}/{max_attempts} for {func.__name__} in {sleep_time:.2f}s")
                    time.sleep(sleep_time)
        return wrapper
    return decorator

# Usage example for crypto price fetching
@retry_with_jitter(max_attempts=4)
def fetch_crypto_price(symbol):
    # Simulate network instability for crypto exchange API
    if random.random() < 0.7:
        raise ConnectionError("Exchange API unstable")
    return 50000.00