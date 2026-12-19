import os
from typing import Any, Dict

def get_env_var(key: str, default: Any, cast: type = str) -> Any:
    """Fetches environment variable or fallback with dynamic casting."""
    val = os.getenv(key)
    try:
        return cast(val) if val is not None else default
    except (ValueError, TypeError):
        return default

class CryptoConfig:
    """Dynamic configuration loader for crypto-tracker-38."""
    def __init__(self):
        self._defaults = {
            "API_URL": "https://api.coingecko.com/api/v3",
            "POLLING_INTERVAL": 60,
            "DEBUG_MODE": False,
            "CURRENCY": "usd"
        }
        self._cache = {}

    def __getattr__(self, name: str) -> Any:
        if name not in self._cache:
            val = get_env_var(name, self._defaults.get(name))
            self._cache[name] = val
        return self._cache[name]

    def reload(self):
        """Wipe cache for configuration refresh."""
        self._cache = {}

settings = CryptoConfig()