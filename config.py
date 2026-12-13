import json
import os
from typing import Any, Dict

class CryptoConfig:
    def __init__(self, path: str = 'config.json'):
        self.path = path
        self.defaults = {
            "api_key": "anonymous",
            "refresh_rate": 60,
            "symbols": ["BTC", "ETH"],
            "endpoint": "https://api.crypto.com/v1"
        }
        self.settings = self._load()

    def _load(self) -> Dict[str, Any]:
        try:
            if os.path.exists(self.path):
                with open(self.path, 'r') as f:
                    data = json.load(f)
                    return {**self.defaults, **data}
        except (IOError, json.JSONDecodeError):
            pass
        return self.defaults

    def get(self, key: str) -> Any:
        return self.settings.get(key, self.defaults.get(key))

    def __getitem__(self, key: str) -> Any:
        return self.get(key)

    def __repr__(self) -> str:
        return f"CryptoConfig({self.settings})"

def get_config() -> CryptoConfig:
    return CryptoConfig()