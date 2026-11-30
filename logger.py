import logging
from typing import Any, Optional

class CryptoLogger:
    """Custom logger for crypto-tracker-38 infrastructure."""

    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger: logging.Logger = logging.getLogger(name)
        self.logger.setLevel(level)
        handler: logging.StreamHandler = logging.StreamHandler()
        fmt: logging.Formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
        handler.setFormatter(fmt)
        self.logger.addHandler(handler)

    def log_trade(self, symbol: str, price: float, side: str) -> None:
        """Formats and emits trade event logs."""
        message: str = f"TRADE EXECUTED: {side.upper()} {symbol} at {price:.2f}"
        self.logger.info(message)

    def log_alert(self, issue: str, context: Optional[dict[str, Any]] = None) -> None:
        """Handles high-priority system alerts with metadata."""
        meta: str = f" | DATA: {context}" if context else ""
        self.logger.critical(f"CRITICAL ALERT: {issue}{meta}")

def get_logger(name: str) -> CryptoLogger:
    """Factory function for standardized logging instances."""
    return CryptoLogger(name)