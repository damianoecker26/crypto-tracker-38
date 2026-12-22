import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger('crypto-tracker-38')

def retry_operation(max_attempts: int = 3, delay: float = 1.0, backoff: float = 2.0) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(f'Operation {func.__name__} failed after {max_attempts} attempts: {e}')
                        raise
                    logger.warning(f'Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {current_delay}s...')
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

@retry_operation(max_attempts=4, delay=0.5)
def fetch_crypto_ticker(endpoint: str) -> dict:
    import urllib.request
    import json
    req = urllib.request.Request(endpoint, headers={'User-Agent': 'CryptoTracker38/1.0'})
    with urllib.request.urlopen(req, timeout=5) as response:
        if response.status != 200:
            raise ConnectionError(f'Bad status: {response.status}')
        return json.loads(response.read().decode('utf-8'))
