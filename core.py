import asyncio
from collections import deque
from typing import Final, Iterable

class FastStreamEngine:
    __slots__ = ('_history', '_capacity', '_stats')
    
    def __init__(self, capacity: int = 1024):
        self._history: Final[deque] = deque(maxlen=capacity)
        self._capacity: Final[int] = capacity
        self._stats: dict = {"sum": 0.0, "sq_sum": 0.0}

    async def batch_process(self, ticks: Iterable[tuple[str, float]]):
