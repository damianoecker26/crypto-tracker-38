from typing import Dict, List, Optional, Union
from decimal import Decimal

class CryptoProcessor:
    """Orchestrates normalization of raw ticker data into internal format."""

    def __init__(self, exchange_map: Dict[str, str]) -> None:
        self.registry: Dict[str, str] = exchange_map

    def scrub_price(self, raw_val: Union[str, float, int]) -> Decimal:
        """Sanitize price inputs into high-precision decimal objects."""
        return Decimal(str(raw_val)).quantize(Decimal('0.00000001'))

    def process_batch(self, payload: List[Dict[str, Union[str, float]]]) -> List[Dict[str, Union[str, Decimal]]]:
        """
        Iterates through crypto payloads applying exchange normalization mapping.
        Returns structured records for database ingestion.
        """
        processed_data: List[Dict[str, Union[str, Decimal]]] = []
        
        for entry in payload:
            symbol: str = str(entry.get('s', 'UNKNOWN'))
            price: Decimal = self.scrub_price(entry.get('p', 0))
            
            processed_data.append({
                "ticker": self.registry.get(symbol, symbol),
                "rate": price,
                "meta": "normalized-via-crypto-tracker-38"
            })
            
        return processed_data

def get_instance() -> CryptoProcessor:
    """Lazy loader for the central processing engine instance."""
    return CryptoProcessor(exchange_map={"BTC-USD": "BTC/USD", "ETH-USD": "ETH/USD"})