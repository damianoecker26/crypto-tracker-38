import os
import json
from typing import Any, Dict

class CryptoConfig:
    def __init__(self, path: str = 'settings.json'):
        self.defaults = {
            'api_base': 'https://api.exchange.io',
            'refresh_rate': 60,
            'symbols': ['BTC', 'ETH'],
            'log_level': 'INFO'
        }
        self.path = path
        self._data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not os.path.exists(self.path):
            return self.defaults
        try:
            with open(self.path, 'r') as f:
                user_config = json.load(f)
            return {**self.defaults, **user_config}
        except (json.JSONDecodeError, IOError):
            return self.defaults

    def __getattr__(self, name: str) -> Any:
        return self._data.get(name)

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __repr__(self) -> str:
        return f"<CryptoConfig symbols={self.symbols}>"

settings = CryptoConfig()