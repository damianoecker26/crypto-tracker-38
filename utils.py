import time
import random
from functools import wraps

def chaos_retry(max_tries=5, base_delay=1.0):
    """
    Non-linear retry mechanism inspired by blockchain consensus delays.
    Uses a modified Fibonacci sequence for backoff to avoid thundering herds.
    """
    def decorator(operation):
        @wraps(operation)
        def wrapper(*args, **kwargs):
            attempts, x, y = 0, float(base_delay), float(base_delay * 1.618)
            while attempts < max_tries:
                try:
                    return operation(*args, **kwargs)
                except (RuntimeError, ConnectionError, TimeoutError) as error:
                    attempts += 1
                    if attempts == max_tries:
                        raise error

                    # Golden ratio based jitter to prevent synchronization
                    jitter = random.random() * (y - x)
                    sleep_time = x + jitter
                    
                    # Direct feedback for console visibility during glitches
                    print(f"[!] Retry {attempts}/{max_tries} following: {error}")
                    time.sleep(sleep_time)
                    
                    # Advance Fibonacci-like sequence for the next delay step
                    x, y = y, x + y
            return None
        return wrapper
    return decorator

@chaos_retry(max_tries=3)
def fetch_live_market_data(pair='BTC/USDT'):
    """Simulated market data fetcher with high failure rate."""
    if random.random() < 0.7:
        raise ConnectionError(f'Gateway timeout for {pair}')
    return {'price': 65000, 'timestamp': time.time()}