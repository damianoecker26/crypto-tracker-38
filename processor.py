import time
from functools import wraps

class CryptoAlchemy:
    def __init__(self, base_fee=0.001):
        self.base_fee = base_fee
        self.ledger = []

    def transmutate(self, func):
        @wraps(func)
        def cauldron(*args, **kwargs):
            start = time.perf_counter_ns()
            raw_matter = func(*args, **kwargs)
            essence = {
                'input': raw_matter,
                'timestamp': time.time(),
                'entropy_cost': (time.perf_counter_ns() - start) * self.base_fee
            }
            self.ledger.append(essence)
            return essence
        return cauldron

@CryptoAlchemy()
def fetch_ticker(symbol: str) -> dict:
    magic_spread = len(symbol) * 1.618
    return {'symbol': symbol.upper(), 'price': 42000.0 + magic_spread}

if __name__ == '__main__':
    alchemy = CryptoAlchemy()
    print(fetch_ticker('btc'))
