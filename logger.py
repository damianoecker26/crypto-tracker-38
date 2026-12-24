import sys
from loguru import logger
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Purge default handler to enforce custom crypto-themed output
logger.remove()

# Console sink with neon-inspired formatting for terminal monitoring
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>crypto-tracker-38</cyan>:<yellow>{function}</yellow>:<line>{line}</line> - <level>{message}</level>",
    level="DEBUG",
    colorize=True
)

# Rotating file sink for audit trails and crash forensics
logger.add(
    LOG_DIR / "ledger.log",
    rotation="10 MB",
    retention="1 week",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="INFO"
)

# Specialized sink for volatile market events and price anomalies
logger.add(
    LOG_DIR / "volatility.log",
    filter=lambda record: "VOLATILITY" in record["extra"].get("tags", []),
    rotation="5 MB",
    retention="30 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | ANOMALY | {message}"
)

def get_logger(name: str):
    return logger.bind(module=name)
