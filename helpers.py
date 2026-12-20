import time
import functools
from decimal import Decimal

def retry_on_failure(retries=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

def format_crypto_amount(value, precision=8):
    """Converts float/str to high-precision Decimal string."""
    return f"{Decimal(str(value)):.{precision}f}"

def sanitize_ticker(ticker):
    """Normalizes coin symbols to uppercase pairs."""
    return str(ticker).strip().upper().replace('/', '_')

def timestamp_ms():
    """Unix epoch in milliseconds for exchange APIs."""
    return int(time.time() * 1000)

def memoize_with_expiry(ttl=60):
    cache = {}
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = str(args) + str(kwargs)
            now = time.time()
            if key in cache and (now - cache[key]['ts'] < ttl):
                return cache[key]['data']
            result = func(*args, **kwargs)
            cache[key] = {'data': result, 'ts': now}
            return result
        return wrapper
    return decorator