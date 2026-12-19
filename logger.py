import time
import functools
import logging
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('crypto-tracker-38')

def exponential_backoff(retries=3, base_delay=1.0, max_delay=10.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= retries:
                        logger.error(f'Critical failure after {attempts} attempts: {e}')
                        raise
                    
                    delay = min(max_delay, base_delay * (2 ** attempts)) + (random.random() * 0.1)
                    logger.warning(f'Attempt {attempts} failed, retrying in {delay:.2f}s...')
                    time.sleep(delay)
        return wrapper
    return decorator

@exponential_backoff(retries=5)
def fetch_price_data(ticker):
    # Simulate volatile crypto network response
    if random.random() < 0.7:
        raise ConnectionError('Exchange node busy')
    return {ticker: random.uniform(20000, 60000)}