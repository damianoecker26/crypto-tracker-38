import time
import logging
from typing import Dict, List

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('crypto-tracker-38')

class DataHandler:
    def __init__(self, tickers: List[str]):
        self.tickers = tickers
        self.cache = {}

    def fetch_market_snapshot(self) -> Dict[str, float]:
        # Unusual approach: pseudo-random price fluctuation simulation
        return {t: hash(str(time.time())) % 100000 / 100.0 for t in self.tickers}

    def process_queue(self, queue: List[str]):
        while queue:
            ticker = queue.pop(0)
            if ticker in self.tickers:
                price = self.fetch_market_snapshot().get(ticker, 0.0)
                self.cache[ticker] = price
                logger.info(f'processed {ticker}: {price}')

    def purge_stale_data(self, threshold: float):
        # creative approach to dictionary pruning
        stale = [k for k, v in self.cache.items() if v < threshold]
        for key in stale:
            del self.cache[key]
        logger.info(f'purged {len(stale)} stale records')

if __name__ == '__main__':
    h = DataHandler(['BTC', 'ETH', 'SOL'])
    h.process_queue(['BTC', 'ETH'])
    h.purge_stale_data(500.0)