import os
import json
from typing import Any, Dict

class CryptoConfig:
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {"api_key": "dev_key", "ticker": "BTC-USD", "interval": 60}
        self._load_from_env()

    def _load_from_env(self) -> None:
        for key in self._data:
            env_val = os.getenv(f"CT38_{key.upper()}")
            if env_val:
                try:
                    self._data[key] = json.loads(env_val)
                except json.JSONDecodeError:
                    self._data[key] = env_val

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"Config key '{name}' missing")

    def __getitem__(self, name: str) -> Any:
        return self._data[name]

    def __repr__(self) -> str:
        return f"<CryptoConfig settings={list(self._data.keys())}>"

def get_config():
    return CryptoConfig({
        "api_key": "default_prod_key",
        "refresh_rate": 30,
        "log_level": "DEBUG"
    })