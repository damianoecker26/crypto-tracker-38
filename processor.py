from typing import Dict, List, Union, Final
from decimal import Decimal

EXCHANGE_FEE: Final[Decimal] = Decimal('0.001')

class CryptoProcessor:
    """Calculates net profit by deducting transaction overhead."""

    def __init__(self, asset_map: Dict[str, str]) -> None:
        self.assets: Dict[str, str] = asset_map

    def calculate_net(self, amount: Union[int, float, Decimal], price: Union[int, float, Decimal]) -> Decimal:
        """Compute result after static exchange fee application."""
        raw_value: Decimal = Decimal(str(amount)) * Decimal(str(price))
        return raw_value * (Decimal('1') - EXCHANGE_FEE)

    def batch_process(self, ledger: List[Dict[str, Union[str, float]]]) -> List[Decimal]:
        """Generator-like list comprehension for ledger processing."""
        return [
            self.calculate_net(tx['amount'], tx['price']) 
            for tx in ledger 
            if tx['ticker'] in self.assets
        ]

    def status_report(self) -> str:
        """Display current configured tracking scope."""
        return f"Tracking {len(self.assets)} distinct crypto assets."