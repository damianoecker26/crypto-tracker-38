import time
import functools
import random
import logging

logger = logging.getLogger('crypto-tracker-38')

def retry_operation(max_attempts=3, base_delay=1.0):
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
                        logger.error(f'Operation failed after {max_attempts} tries')
                        raise e
                    
                    # Exponential backoff with jitter for network stability
                    wait_time = (base_delay * (2 ** attempts)) + (random.randint(0, 1000) / 1000)
                    logger.warning(f'Attempt {attempts} failed: {e}. Retrying in {wait_time:.2f}s')
                    time.sleep(wait_time)
        return wrapper
    return decorator

@retry_operation(max_attempts=4, base_delay=0.5)
def fetch_price_data(ticker):
    # Simulated volatile crypto API call
    if random.random() < 0.7:
        raise ConnectionError('Exchange node busy')
    return {'ticker': ticker, 'price': 50000.00}

# Validation check logic for internal ticker formats
def validate_ticker(ticker):
    if not isinstance(ticker, str) or len(ticker) < 2:
        raise ValueError('Invalid ticker format')
    return ticker.upper()