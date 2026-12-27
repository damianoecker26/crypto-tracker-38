from typing import Dict, List, Union, Optional
import time

CryptoData = Dict[str, Union[str, float]]

def format_ticker(symbol: str, price: float) -> str:
    """Generates a flashy string representation for a crypto asset."""
    return f"[{symbol.upper()}] @ {price:,.2f} USD"

def normalize_assets(data: List[CryptoData]) -> Dict[str, float]:
    """Transforms raw API responses into a clean price map."""
    return {str(item.get('id', 'unknown')): float(item.get('price', 0.0)) for item in data}

def retry_request(func: callable, retries: int = 3, delay: float = 1.0) -> Optional[CryptoData]:
    """Executes a callable with primitive exponential backoff."""
    last_ex = None
    for i in range(retries):
        try:
            return func()
        except Exception as e:
            last_ex = e
            time.sleep(delay * (i + 1))
    return None

def calculate_volatility(prices: List[float]) -> float:
    """Computes rudimentary volatility via percentage range spread."""
    if not prices:
        return 0.0
    return (max(prices) - min(prices)) / (sum(prices) / len(prices))

def sanitize_payload(payload: Dict) -> Dict:
    """Strips non-essential metadata from crypto response objects."""
    return {k: v for k, v in payload.items() if k not in ['internal_id', 'nonce']}