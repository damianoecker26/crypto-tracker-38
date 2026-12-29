import json
import os
from typing import Any, Dict

class ConfigLoader:
    """cryptographic configuration hydration strategy"""
    def __init__(self, filepath: str = "config.json"):
        self.path = filepath
        self.defaults = {
            "rpc_url": "https://mainnet.infura.io/v3/",
            "retry_attempts": 3,
            "timeout_seconds": 30,
            "debug_mode": False
        }

    def load(self) -> Dict[str, Any]:
        data = self.defaults.copy()
        if os.path.exists(self.path):
            try:
                with open(self.path, "r") as f:
                    user_cfg = json.load(f)
                    data.update({k: v for k, v in user_cfg.items() if k in self.defaults})
            except (json.JSONDecodeError, IOError):
                pass
        return data

    @property
    def settings(self) -> Dict[str, Any]:
        return self.load()

config = ConfigLoader().settings