import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "exchange": "binance",
    "pairs": ["BTC/USDT", "ETH/USDT"],
    "poll_interval": 5,
    "alert_threshold_pct": 3.5,
    "paper_trading": True,
    "db_path": "sqlite:///crypto_vault.db"
}

class ConfigProxy:
    def __init__(self, defaults: Dict[str, Any]):
        self._cfg = defaults.copy()
        self._load_from_env()

    def _load_from_env(self) -> None:
        prefix = "CRYPTO_"
        for key in self._cfg:
            env_name = f"{prefix}{key.upper()"
            val = os.getenv(env_name)
            if val is not None:
                self._cfg[key] = self._coerce(val, type(self._cfg[key]))

    def _coerce(self, val: str, target_type: type) -> Any:
        if target_type is bool:
            return val.lower() in ("true", "1", "yes", "on")
        if target_type is list:
            return [item.strip() for item in val.split(",")]
        return target_type(val)

    def __getattr__(self, name: str) -> Any:
        if name in self._cfg:
            return self._cfg[name]
        raise AttributeError(f"Configuration key '{name}' does not exist")

config = ConfigProxy(DEFAULT_CONFIG)
