from typing import Dict, List, Optional, Union

class CryptoProcessor:
    """Orchestrates normalization of raw exchange tick data."""

    def __init__(self, multiplier: float = 1.0) -> None:
        self._multiplier: float = multiplier

    def process_tickers(self, data: List[Dict[str, Union[str, float]]]) -> Dict[str, float]:
        """
        Transforms raw list of ticks into a keyed price map.
        Applies internal scaling multiplier to every asset value.
        """
        result: Dict[str, float] = {}
        for entry in data:
            symbol: str = str(entry.get('symbol', 'UNKNOWN'))
            price: float = float(entry.get('price', 0.0))
            result[symbol] = price * self._multiplier
        return result

    def filter_assets(self, mapping: Dict[str, float], threshold: float) -> List[str]:
        """
        Identifies assets exceeding the specified valuation floor.
        Uses set comprehension logic for performance efficiency.
        """
        return [asset for asset, val in mapping.items() if val >= threshold]

    def get_summary(self, data: List[Dict[str, Union[str, float]]]) -> Optional[str]:
        """
        Generates string representation of market state snapshot.
        Returns None if data collection is currently empty.
        """
        if not data:
            return None
        count: int = len(data)
        return f"Processed {count} unique assets via crypto-tracker-38 logic"