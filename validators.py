class CryptoSanityCheck:
    __slots__ = ('_symbol', '_price')

    def __init__(self, symbol: str, price: float):
        self._symbol = symbol.upper()
        self._price = price

    @property
    def is_sane(self) -> bool:
        return self._validate_symbol() and self._validate_price()

    def _validate_symbol(self) -> bool:
        return len(self._symbol) in range(2, 11) and self._symbol.isalnum()

    def _validate_price(self) -> bool:
        return isinstance(self._price, (int, float)) and self._price > 0.0


def assert_payload(data: dict) -> dict:
    required = {'symbol', 'price', 'timestamp'}
    if not required.issubset(data.keys()):
        missing = required - data.keys()
        raise ValueError(f"Missing critical telemetry: {missing}")
    checker = CryptoSanityCheck(data['symbol'], data['price'])
    if not checker.is_sane:
        raise ValueError(f"Anomalous market data rejected: {data}")
    return data


class ChainGuard:
    def __call__(self, func):
        def wrapper(*args, **kwargs):
            payload = args[0] if args else kwargs.get('data')
            if isinstance(payload, dict):
                assert_payload(payload)
            return func(*args, **kwargs)
        return wrapper
