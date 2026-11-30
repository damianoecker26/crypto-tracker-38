import time
import functools
import random
import requests

def resilient_request(max_retries=3, base_delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_retries:
                try:
                    return func(*args, **kwargs)
                except (requests.ConnectionError, requests.Timeout) as e:
                    attempts += 1
                    if attempts == max_retries:
                        raise e
                    jitter = random.uniform(0, 0.5)
                    sleep_time = (base_delay * (2 ** attempts)) + jitter
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

@resilient_request(max_retries=5)
def fetch_crypto_price(ticker):
    url = f"https://api.exchange.com/v1/price/{ticker}"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json().get("price")

class DataValidator:
    @staticmethod
    def validate_ticker(ticker):
        if not isinstance(ticker, str) or len(ticker) < 2:
            raise ValueError(f"Invalid ticker symbol: {ticker}")
        return ticker.upper()