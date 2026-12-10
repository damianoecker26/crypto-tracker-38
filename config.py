import os
import json
from typing import Any, Dict

class ConfigLoader:
    """Dynamic crypto configuration loader with sensible defaults."""
    _DEFAULTS = {
        "api_key": "anonymous",
        "base_url": "https://api.coingecko.com/api/v3",
        "refresh_interval": 60,
        "debug_mode": False
    }

    def __init__(self, path: str = "settings.json"):
        self.path = path
        self.settings = self._DEFAULTS.copy()
        self.load()

    def load(self) -> None:
        try:
            if os.path.exists(self.path):
                with open(self.path, 'r') as f:
                    user_data = json.load(f)
                    self.settings.update(user_data)
        except (json.JSONDecodeError, IOError):
            pass

    def get(self, key: str, default: Any = None) -> Any:
        return self.settings.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self.settings[key]

    def __repr__(self) -> str:
        return f"<Config(active_keys={list(self.settings.keys())})>"

config = ConfigLoader()