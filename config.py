import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic configuration ingestion with environment defaults."""
    _DEFAULTS = {
        "API_URL": "https://api.exchange.crypto/v1",
        "POLLING_INTERVAL": 60,
        "RETRY_LIMIT": 5,
        "ENABLE_LOGGING": True,
        "LOG_LEVEL": "INFO"
    }

    def __init__(self, prefix: str = "CRYPTO_"):
        self.prefix = prefix
        self._settings = self._DEFAULTS.copy()
        self._load_from_env()

    def _load_from_env(self) -> None:
        for key in self._DEFAULTS:
            env_val = os.getenv(f"{self.prefix}{key}")
            if env_val is not None:
                target_type = type(self._DEFAULTS[key])
                try:
                    self._settings[key] = target_type(env_val)
                except (ValueError, TypeError):
                    pass

    def get(self, key: str, default: Any = None) -> Any:
        return self._settings.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._settings[key]

    def __repr__(self) -> str:
        return f"<Config(items={len(self._settings)})>"

config = ConfigLoader()