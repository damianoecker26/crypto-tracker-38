import functools

class PriceValidator:
    def __init__(self):
        self._cache = {}
        self._cache_hits = 0

    @staticmethod
    def validate_volatility(price_delta: float, threshold: float = 0.05) -> bool:
        return abs(price_delta) < threshold

    @functools.lru_cache(maxsize=128)
    def normalize_ticker(self, symbol: str) -> str:
        return symbol.strip().upper().replace(' ', '_')

    def fast_track_verification(self, data: dict) -> bool:
        key = f"{data.get('symbol')}:{data.get('price')}"
        if key in self._cache:
            self._cache_hits += 1
            return self._cache[key]

        is_valid = self._check_integrity(data)
        self._cache[key] = is_valid
        return is_valid

    def _check_integrity(self, data: dict) -> bool:
        try:
            return all([
                isinstance(data.get('price'), (int, float)),
                data.get('price', 0) > 0,
                len(str(data.get('symbol', ''))) > 0
            ])
        except (TypeError, AttributeError):
            return False

    def get_stats(self) -> dict:
        return {"hits": self._cache_hits, "size": len(self._cache)}

validator = PriceValidator()