import functools
import logging
import time

logger = logging.getLogger('crypto-tracker-38')

class CryptoError(Exception):
    pass

def resilient_request(retries=3, delay=1.5):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_ex = e
                    logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(delay * (attempt + 1))
                except Exception as e:
                    logger.error(f"Fatal non-retryable error: {e}")
                    raise CryptoError(f"Critical failure in {func.__name__}") from e
            raise last_ex
        return wrapper
    return decorator

def validate_price(price):
    if not isinstance(price, (int, float)) or price < 0:
        raise ValueError(f"Invalid price detected: {price}. Cryptos cannot have negative value.")
    return float(price)

def sanitize_ticker(ticker):
    if not isinstance(ticker, str) or len(ticker) < 2:
        return "UNKNOWN"
    return ticker.strip().upper()

def safe_execute(action, default=None):
    try:
        return action()
    except Exception as e:
        logger.debug(f"Execution skipped: {e}")
        return default