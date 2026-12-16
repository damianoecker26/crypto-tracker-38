import functools
from typing import Dict, Any, Callable

def normalize_crypto_data(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Dict[str, Any]:
        raw_data = func(*args, **kwargs)
        return {
            "ticker": str(raw_data.get("s", "UNKNOWN")).upper(),
            "price": float(raw_data.get("p", 0.0)),
            "vol": float(raw_data.get("v", 0.0)),
            "ts": int(raw_data.get("t", 0)),
            "_meta": "crypto-tracker-38-native"
        }
    return wrapper

@normalize_crypto_data
def mock_exchange_stream(symbol: str) -> Dict[str, Any]:
    # Simulating raw websocket payload structure
    return {
        "s": symbol,
        "p": 54321.09,
        "v": 1.25,
        "t": 1672531200
    }

def batch_transform(data_list: list) -> list:
    return [normalize_crypto_data(lambda x: x)(d) for d in data_list]

if __name__ == "__main__":
    data = mock_exchange_stream("BTCUSDT")
    print(f"Processed payload: {data}")