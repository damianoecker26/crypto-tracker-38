import os
from typing import Any, Dict

class CryptoConfig(dict):
    def __init__(self, defaults: Dict[str, Any]):
        super().__init__(defaults)
        self.load_from_env()

    def load_from_env(self) -> None:
        prefix = "CRYPTO_"
        for key in self.keys():
            env_key = f"{prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                self[key] = self._cast(val)

    def _cast(self, val: str) -> Any:
        if val.lower() in ('true', 'false'):
            return val.lower() == 'true'
        try:
            return int(val)
        except ValueError:
            try:
                return float(val)
            except ValueError:
                return val

    def __getattr__(self, item: str) -> Any:
        if item in self:
            return self[item]
        raise AttributeError(f"Config missing: {item}")

DEFAULT_CONFIG = {
    "exchange": "binance",
    "pair": "BTC/USDT",
    "poll_interval": 5,
    "dry_run": True,
    "max_spread_pct": 0.15
}

settings = CryptoConfig(DEFAULT_CONFIG)
