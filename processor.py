import time
import random
from functools import wraps

def retry_operation(max_attempts=3, backoff_factor=1.5):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            delay = 1
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
                    sleep_time = delay + random.uniform(0, 0.5)
                    time.sleep(sleep_time)
                    delay *= backoff_factor
        return wrapper
    return decorator

@retry_operation(max_attempts=4)
def fetch_crypto_price(ticker):
    # Simulate network fluctuation for crypto tracking
    if random.random() < 0.7:
        raise ConnectionError(f'Market jitter on {ticker}')
    return {'ticker': ticker, 'price': random.uniform(100, 50000)}