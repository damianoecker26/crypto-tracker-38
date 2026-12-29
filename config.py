import os
import json
from typing import Any, Dict

class CryptoConfig:
    """Dynamic configuration loader with fallback defaults."""
    _DEFAULTS = {
        "api_key": "dev_test_key",
        "refresh_rate": 30,
        "target_pairs": ["BTC/USD", "ETH/USD"],
        "db_path": "/tmp/crypto.db"
    }

    def __init__(self, path: str = "config.json"):
        self._path = path
        self._data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not os.path.exists(self._path):
            return self._DEFAULTS.copy()
        try:
            with open(self._path, "r") as f:
                loaded = json.load(f)
                return {**self._DEFAULTS, **loaded}
        except (json.JSONDecodeError, IOError):
            return self._DEFAULTS.copy()

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __repr__(self) -> str:
        return f"CryptoConfig(loaded_keys={list(self._data.keys())})"