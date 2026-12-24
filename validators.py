import logging
from typing import Any, Optional

logger = logging.getLogger(__name__)

class CryptoValidator:
    @staticmethod
    def sanitize_ticker(ticker: Any) -> Optional[str]:
        try:
            if not isinstance(ticker, str):
                raise ValueError(f"Invalid ticker type: {type(ticker)}")
            
            clean = ticker.strip().upper()
            if len(clean) < 2 or len(clean) > 10:
                raise ValueError(f"Out of range ticker length: {len(clean)}")
            
            return clean
        except (ValueError, AttributeError) as e:
            logger.error(f"Sanitization failure for {ticker}: {e}")
            return None

    @staticmethod
    def validate_price(price: Any) -> float:
        try:
            val = float(price)
            if val < 0:
                raise ValueError("Negative price detected")
            return val
        except (ValueError, TypeError):
            logger.warning(f"Invalid price data received: {price}, defaulting to 0.0")
            return 0.0

    @staticmethod
    def check_volatility(current: float, previous: float, threshold: float = 0.5) -> bool:
        if previous <= 0:
            return False
        change = abs((current - previous) / previous)
        return change < threshold