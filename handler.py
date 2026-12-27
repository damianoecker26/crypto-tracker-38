import time
import random
from functools import wraps

def retry_with_jitter(max_attempts=3, base_delay=1.0):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
                    sleep_time = (base_delay * (2 ** attempts)) + (random.random() * 0.5)
                    time.sleep(sleep_time)
        return wrapper
    return decorator

class CryptoNetworkHandler:
    def __init__(self, api_client):
        self.client = api_client

    @retry_with_jitter(max_attempts=4, base_delay=0.5)
    def fetch_price(self, symbol):
        return self.client.get_ticker(symbol)

    @retry_with_jitter(max_attempts=3)
    def broadcast_tx(self, raw_tx):
        return self.client.post_transaction(raw_tx)