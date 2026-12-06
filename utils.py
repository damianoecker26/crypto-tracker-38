import time
import functools
import random

def resilient_network_op(retries=3, backoff=1.5, exceptions=(Exception,)):
    """decorator for exponential backoff strategy with jitter"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt == retries:
                        raise e
                    delay = (backoff ** attempt) + (random.random() * 0.5)
                    time.sleep(delay)
        return wrapper
    return decorator

# crypto-tracker-38 specific utility hook
def quick_check_node(url):
    # minimal liveness probe for exchange APIs
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.status == 200
    except:
        return False