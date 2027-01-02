import time
import random
from functools import wraps

def retry_with_backoff(retries=3, backoff_in_seconds=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            x = 0
            while x < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    x += 1
                    if x == retries:
                        raise e
                    sleep_time = (backoff_in_seconds * (2 ** x)) + (random.randint(0, 1000) / 1000)
                    time.sleep(sleep_time)
        return wrapper
    return decorator

@retry_with_backoff(retries=5, backoff_in_seconds=0.5)
def fetch_price(ticker):
    # Simulate network instability for crypto exchange API
    if random.random() < 0.7:
        raise ConnectionError(f'Market jitter on {ticker}')
    return {'ticker': ticker, 'price': random.uniform(20000, 60000)}