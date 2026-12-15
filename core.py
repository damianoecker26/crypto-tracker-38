from typing import Dict, List, Any
import time

class CryptoEngine:
    """Core processor for crypto-tracker-38 ticker polling."""

    def __init__(self, symbols: List[str]) -> None:
        self.symbols: List[str] = symbols
        self.history: Dict[str, List[float]] = {s: [] for s in symbols}

    def update_metrics(self, data: Dict[str, float]) -> None:
        """Append live market feed to internal history buffers."""
        for symbol, price in data.items():
            if symbol in self.history:
                self.history[symbol].append(price)

    def get_volatility(self, symbol: str) -> float:
        """Calculate basic price spread variation for a symbol."""
        prices: List[float] = self.history.get(symbol, [])
        if len(prices) < 2:
            return 0.0
        return max(prices) - min(prices)

    def snapshot(self) -> Dict[str, Any]:
        """Generate a summarized state of all tracked assets."""
        return {
            "timestamp": time.time(),
            "stats": {s: self.get_volatility(s) for s in self.symbols}
        }

def process_feed(engine: CryptoEngine, raw_data: Dict[str, float]) -> None:
    """Injection pipe for incoming external crypto streams."""
    engine.update_metrics(raw_data)