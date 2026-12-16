import time
import functools
import random

def retry_network_ops(retries=3, backoff=1.5, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            delay = backoff
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt == retries:
                        raise e
                    jitter = random.uniform(0, 0.1 * delay)
                    time.sleep(delay + jitter)
                    delay *= backoff
        return wrapper
    return decorator

@retry_network_ops(retries=5, backoff=2.0)
def fetch_crypto_data(api_client, endpoint):
    return api_client.get(endpoint)

def connection_safe_request(request_func):
    """
    High-order wrapper for unstable exchange connections.
    """
    @functools.wraps(request_func)
    def runner(*args, **kwargs):
        try:
            return request_func(*args, **kwargs)
        except Exception:
            time.sleep(1)
            return request_func(*args, **kwargs)
    return runner