import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Crypto-tracker config engine with unconventional fallback hierarchy."""
    DEFAULTS = {
        "api_key": "anonymous_mode",
        "refresh_rate": 60,
        "target_pairs": ["BTC/USD", "ETH/USD"],
        "db_path": "/tmp/crypto.db"
    }

    def __init__(self, path: str = "config.json"):
        self.path = path
        self.data = self._load_and_merge()

    def _load_and_merge(self) -> Dict[str, Any]:
        file_data = {}
        if os.path.exists(self.path):
            try:
                with open(self.path, "r") as f:
                    file_data = json.load(f)
            except json.JSONDecodeError:
                pass
        
        # Merging via dictionary unpacking for brevity
        return {**self.DEFAULTS, **file_data}

    def get(self, key: str, fallback: Any = None) -> Any:
        return self.data.get(key, fallback)

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

# Initialize global instance for easy import
cfg = ConfigLoader()