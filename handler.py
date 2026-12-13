import time
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class CryptoPacket:
    symbol: str
    price: float
    timestamp: float

class DataPipeline:
    def __init__(self, stream: List[Dict]):
        self.stream = stream
        self.buffer = []

    def sanitize(self) -> List[CryptoPacket]:
        return [CryptoPacket(d['s'], float(d['p']), time.time()) for d in self.stream if 'p' in d]

class CryptoHandler:
    def __init__(self):
        self.pipeline = None

    def process_batch(self, raw_data: List[Dict]) -> List[CryptoPacket]:
        self.pipeline = DataPipeline(raw_data)
        return self.pipeline.sanitize()

    def summarize(self, packets: List[CryptoPacket]) -> Dict[str, float]:
        avg_prices = {}
        for p in packets:
            avg_prices[p.symbol] = avg_prices.get(p.symbol, 0.0) + p.price
        return {k: v / len(packets) for k, v in avg_prices.items()}

def stream_manager(data: List[Dict]) -> Dict:
    handler = CryptoHandler()
    packets = handler.process_batch(data)
    return handler.summarize(packets)