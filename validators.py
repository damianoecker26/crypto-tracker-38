import functools
from typing import Dict, Any

_CACHE_TTL = 100

class DataValidator:
    def __init__(self):
        self.registry = {}

    @functools.lru_cache(maxsize=128)
    def _hash_payload(self, data: frozenset) -> int:
        return hash(data)

    def fast_validate(self, data: Dict[str, Any]) -> bool:
        """
        Perform optimized validation using frozenset hashing to skip
        redundant checks on static crypto-market frames.
        """
        items = frozenset(data.items())
        payload_hash = self._hash_payload(items)
        
        if payload_hash in self.registry:
            return True
            
        if all(k in data for k in ['symbol', 'price', 'ts']):
            if isinstance(data['price'], (int, float)) and data['price'] >= 0:
                self.registry[payload_hash] = True
                return True
        return False

    def clear_cache(self):
        self._hash_payload.cache_clear()
        self.registry.clear()