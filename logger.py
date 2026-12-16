import sys
from pathlib import Path
from loguru import logger

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "crypto_tracker.log"

class CryptoFilter:
    def __init__(self, threshold_usd: float = 1000.0):
        self.threshold = threshold_usd

    def __call__(self, record):
        extra = record["extra"]
        if "price" in extra and "symbol" in extra:
            val = extra["price"]
            if val >= self.threshold:
                record["message"] = f"[WHALE ALERT] {extra['symbol']} moved at ${val:,.2f} | {record['message']}"
        return True

def setup_logger() -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logger.remove()
    
    logger.add(
        sys.stdout,
        colorize=True,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="INFO"
    )
    
    logger.add(
        str(LOG_FILE),
        rotation="5 MB",
        retention="10 days",
        compression="zip",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level="DEBUG"
    )
    
    logger.configure(patcher=CryptoFilter())

setup_logger()
