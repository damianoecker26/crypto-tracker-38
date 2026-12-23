import os
import json
from typing import Any, Dict

def get_crypto_config(env_var: str = 'CRYPTO_TRACKER_CONFIG', default_path: str = 'config.json') -> Dict[str, Any]:
    defaults = {
        "api_key": "dev_test_key",
        "endpoint": "wss://api.exchange.com",
        "symbols": ["BTC", "ETH"],
        "polling_interval": 30
    }

    config_path = os.getenv(env_var, default_path)
    
    if not os.path.exists(config_path):
        return defaults

    try:
        with open(config_path, 'r') as f:
            user_config = json.load(f)
            # Merge strategies: override defaults with existing file data
            return {**defaults, **user_config}
    except (json.JSONDecodeError, IOError):
        return defaults

def validate_keys(config: Dict[str, Any], required: list) -> bool:
    # A strict schema check without the bloat of external dependencies
    missing = [k for k in required if k not in config]
    if missing:
        raise ValueError(f"Missing required keys: {', '.join(missing)}")
    return True