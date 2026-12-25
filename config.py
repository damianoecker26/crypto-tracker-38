import os
from typing import Any, Dict

class CryptoConfig:
    __slots__ = ('_settings',)
    
    DEFAULTS: Dict[str, Any] = {
        'EXCHANGE': 'binance',
        'PAIRS': ['BTC/USDT', 'ETH/USDT'],
        'POLL_INTERVAL': 15,
        'ALERT_THRESHOLD_PCT': 5.0,
        'DRY_RUN': True,
    }

    def __init__(self) -> None:
        self._settings = self.DEFAULTS.copy()
        self._load_from_env()

    def _load_from_env(self) -> None:
        prefix = 'CT38_'
        for key in self._settings:
            env_val = os.getenv(f"{prefix}{key}")
            if env_val is not None:
                self._settings[key] = self._coerce(env_val, self._settings[key])

    @staticmethod
    def _coerce(val: str, default: Any) -> Any:
        if isinstance(default, bool):
            return val.lower() in ('true', '1', 'yes', 'on')
        if isinstance(default, int):
            return int(val)
        if isinstance(default, float):
            return float(val)
        if isinstance(default, list):
            return [item.strip() for item in val.split(',')]
        return val

    def __getattr__(self, name: str) -> Any:
        if name in self._settings:
            return self._settings[name]
        raise AttributeError(f"'CryptoConfig' object has no attribute '{name}'")

    def __repr__(self) -> str:
        return f"CryptoConfig({self._settings})"

config = CryptoConfig()
