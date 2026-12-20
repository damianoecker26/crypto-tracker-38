import time
from typing import Dict, Any, Generator

class CryptoProcessor:
    def __init__(self, threshold: float = 1000.0) -> None:
        self.threshold = threshold
        self._cache: Dict[str, float] = {}

    def __call__(self, feed: Generator[Dict[str, Any], None, None]) -> Generator[Dict[str, Any], None, None]:
        for tick in feed:
            symbol = tick.get('symbol', 'UNKNOWN')
            price = float(tick.get('price', 0.0))
            delta = price - self._cache.get(symbol, price)
            self._cache[symbol] = price
            
            anomaly = abs(delta) >= self.threshold
            yield {
                'symbol': symbol,
                'price': price,
                'delta': delta,
                'anomaly': anomaly,
                'epoch': time.time()
            }

    def purge(self) -> None:
        self._cache.clear()
