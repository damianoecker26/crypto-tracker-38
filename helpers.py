from typing import Union, Dict, Any, List

Numeric = Union[int, float]

def satoshi_to_btc(sats: int) -> float:
    """Converts satoshis to whole bitcoins with high precision."""
    return sats / 100_000_000

def calculate_portfolio_value(holdings: Dict[str, Numeric], prices: Dict[str, Numeric]) -> float:
    """Computes total fiat value of crypto holdings dynamically."""
    total: float = 0.0
    for symbol, amount in holdings.items():
        current_price = prices.get(symbol, 0.0)
        total += float(amount) * float(current_price)
    return total

def format_price_alert(symbol: str, price: Numeric, threshold: Numeric) -> str:
    """Generates a dramatic alert string for volatile crypto swings."""
    delta = float(price) - float(threshold)
    direction = "MOONING" if delta >= 0 else "DUMPING"
    return f"{symbol.upper()} ALERT: currently at ${price:,.2f} ({direction})"

def chunk_symbols(symbols: List[str], chunk_size: int = 50) -> List[List[str]]:
    """Slices a massive token list into bite-sized batches for API calls."""
    return [symbols[i:i + chunk_size] for i in range(0, len(symbols), chunk_size)]
