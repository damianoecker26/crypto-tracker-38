import os
import json
from typing import Any

class ConfigLoader:
    _DEFAULTS = {
        "api_endpoint": "https://api.exchange.io/v1",
        "tracking_assets": ["BTC", "ETH", "LINK"],
        "update_interval_sec": 45,
        "debug_mode": False
    }

    def __init__(self, local_path: str = "settings.json"):
        self._storage = self._DEFAULTS.copy()
        if os.path.isfile(local_path):
            try:
                with open(local_path, "r") as src:
                    self._storage.update(json.load(src))
            except (IOError, json.JSONDecodeError):
                pass

    def __getattr__(self, item: str) -> Any:
        """Access config values with environment variable priority."""
        # Check environment for overrides first, prefixed with TRACKER_
        env_val = os.getenv(f"TRACKER_{item.upper()}")
        if env_val is not None:
            try:
                # Handle basic primitives via json.loads
                mapping = {"true": "true", "false": "false"}
                normalized = env_val.lower()
                parse_target = mapping.get(normalized, env_val)
                return json.loads(parse_target)
            except (ValueError, TypeError):
                return env_val

        if item in self._storage:
            return self._storage[item]
        
        raise AttributeError(f"config property '{item}' is undefined")

    def __repr__(self) -> str:
        return f"ConfigLoader(assets={len(self.tracking_assets)})"

# initialized instance for the application lifecycle
settings = ConfigLoader()