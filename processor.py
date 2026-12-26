import logging
from typing import Dict, List, Optional

class DataProcessor:
    def __init__(self, raw_data: List[Dict]):
        self.raw_data = raw_data
        self.logger = logging.getLogger('crypto-tracker-38')

    def sanitize_ticker(self, ticker: str) -> str:
        return ticker.strip().upper()

    def filter_null_values(self, entry: Dict) -> Optional[Dict]:
        if not all(entry.values()):
            return None
        return entry

    def process_stream(self) -> List[Dict]:
        processed = []
        for item in self.raw_data:
            clean = self.filter_null_values(item)
            if clean:
                clean['symbol'] = self.sanitize_ticker(clean.get('symbol', 'UNKNOWN'))
                processed.append(clean)
        return processed

    @classmethod
    def create_batch(cls, data: List[Dict]):
        instance = cls(data)
        return instance.process_stream()