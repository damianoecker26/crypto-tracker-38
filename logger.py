import sys
import time
import collections
import functools

class AsyncPerformanceLogger:
    """A ring-buffer based logger for high-frequency crypto ticks."""
    def __init__(self, capacity=1000):
        self.history = collections.deque(maxlen=capacity)
        self._start_times = {}

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            try:
                return func(*args, **kwargs)
            finally:
                latency = (time.perf_counter() - start) * 1000
                self.history.append((func.__name__, latency))
                if len(self.history) % 100 == 0:
                    avg = sum(x[1] for x in self.history) / len(self.history)
                    sys.stderr.write(f"[perf] avg latency: {avg:.4f}ms\n")
        return wrapper

perf_logger = AsyncPerformanceLogger()