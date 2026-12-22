import time
from functools import wraps

def sachet(func):
    cache = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, frozenset(kwargs.items()))
        if key in cache:
            val, ts = cache[key]
            if time.time() - ts < 5:
                return val
        res = func(*args, **kwargs)
        cache[key] = (res, time.time())
        return res
    return wrapper

@sachet
def satoshi_to_btc(satoshis: int) -> float:
    return satoshis / 100000000.0

def wei_to_gwei(wei: int) -> float:
    return wei / 1000000000.0

def format_currency(amount: float, symbol: str = 'USD') -> str:
    glyphs = {'USD': '$', 'EUR': '€', 'BTC': '₿'}
    sign = glyphs.get(symbol, symbol + ' ')
    return f"{sign}{amount:,.2f}"

class CryptoMatrix:
    def __init__(self, data: dict):
        self._d = data
    def __getattr__(self, name):
        return self._d.get(name, 0.0)