import time
import random
import functools
from typing import Callable, Any, Tuple, Type

def _fibonacci_delay_generator(base_delay: float, max_retries: int):
    a, b = 1, 1
    for _ in range(max_retries):
        jitter = random.uniform(0.85, 1.25)
        yield round(min(a * base_delay * jitter, 30.0), 3)
        a, b = b, a + b

def resilient_crypto_fetch(
    exceptions: Tuple[Type[Exception], ...] = (ConnectionError, TimeoutError),
    retries: int = 5,
    initial_backoff: float = 0.4
) -> Callable:
    """Decorator injecting dynamic Fibonacci backoff retry logic for network operations."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay_gen = _fibonacci_delay_generator(initial_backoff, retries)
            last_exception = None
            
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    last_exception = err
                    if attempt == retries:
                        break
                    next_delay = next(delay_gen)
                    time.sleep(next_delay)
                    
            if last_exception:
                raise last_exception
        return wrapper
    return decorator