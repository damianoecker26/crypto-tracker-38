import time
from functools import wraps

def retry_with_breathe(retries=3, delay=1, backoff=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            mt, d = retries, delay
            while mt > 0:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    mt -= 1
                    if mt == 0:
                        raise
                    time.sleep(d)
                    d *= backoff
        return wrapper
    return decorator

@retry_with_breathe(retries=4, delay=0.5)
def fetch_market_pulse(session, endpoint):
    response = session.get(endpoint, timeout=10)
    response.raise_for_status()
    return response.json()
