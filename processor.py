import logging
from typing import Dict, List, Any
from decimal import Decimal

class DataProcessor:
    def __init__(self, volatility_threshold: Decimal = Decimal('0.05')):
        self.threshold = volatility_threshold
        self.logger = logging.getLogger('crypto-tracker-38')

    def sanitize_ticker(self, symbol: str) -> str:
        return symbol.strip().upper().replace('/', '_')

    def analyze_trend(self, prices: List[float]) -> Dict[str, Any]:
        if not prices or len(prices) < 2:
            return {'signal': 'HOLD', 'volatility': 0.0}

        diff = Decimal(str(prices[-1])) - Decimal(str(prices[-2]))
        volatility = abs(diff / Decimal(str(prices[-2])))
        
        signal = 'BUY' if diff > 0 and volatility > self.threshold else 'SELL' if diff < 0 else 'HOLD'
        
        return {
            'signal': signal,
            'volatility': float(volatility),
            'change': float(diff)
        }

    def batch_process(self, raw_data: Dict[str, List[float]]) -> Dict[str, Dict[str, Any]]:
        return {self.sanitize_ticker(k): self.analyze_trend(v) for k, v in raw_data.items()}

def get_processor() -> DataProcessor:
    return DataProcessor()