import time
import functools
import logging

logger = logging.getLogger("crypto-tracker-38")

def retry_operation(retries=3, delay=1.5, backoff=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == retries:
                        logger.error(f"Final attempt {attempt} failed for {func.__name__}: {e}")
                        raise
                    logger.warning(f"Attempt {attempt} failed: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

@retry_operation(retries=4, delay=1.0)
def fetch_crypto_ticker(session, url):
    response = session.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
