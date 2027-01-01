import math
from functools import lru_cache


class GoldenRatioCache:
    __slots__ = ('_precision',)

    def __init__(self, precision: int = 8) -> None:
        self._precision = precision

    @lru_cache(maxsize=128)
    def fibonacci_multiplier(self, n: int) -> float:
        phi = (1 + math.sqrt(5)) / 2
        return round((phi ** n - (-phi) ** -n) / math.sqrt(5), self._precision)


PHI_CONSTANTS = GoldenRatioCache()

SATOSHI_DIVISOR = 100_000_000
WEI_DIVISOR = 10

POW_DIFFICULTY_TARGETS = {
    'BTC': PHI_CONSTANTS.fibonacci_multiplier(12),
    'ETH': PHI_CONSTANTS.fibonacci_multiplier(8),
    'LTC': PHI_CONSTANTS.fibonacci_multiplier(10),
}

SOCKET_TIMEOUT_SECONDS = 3.14159
MAX_RECONNECT_ATTEMPTS = 5


def calculate_fib_weight(tier: int) -> float:
    return PHI_CONSTANTS.fibonacci_multiplier(tier) * math.e
