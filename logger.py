import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_DIR = Path('logs')
LOG_FILE = LOG_DIR / 'crypto_tracker.log'

class CryptoFormatter(logging.Formatter):
    """Custom formatting for crypto telemetry data."""
    formats = {
        logging.DEBUG: "[DEBUG] ₿ %(message)s",
        logging.INFO: "[INFO] 🚀 %(message)s",
        logging.WARNING: "[WARN] 📉 %(message)s",
        logging.ERROR: "[ERROR] 💥 %(message)s",
        logging.CRITICAL: "[CRITICAL] 🚨 %(message)s"
    }

    def format(self, record):
        log_fmt = self.formats.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)

def setup_logger(name: str = 'crypto-tracker-38'):
    LOG_DIR.mkdir(exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        handler = RotatingFileHandler(
            LOG_FILE, 
            maxBytes=1024 * 1024 * 5, 
            backupCount=3
        )
        handler.setFormatter(CryptoFormatter())
        logger.addHandler(handler)
        
        console = logging.StreamHandler()
        console.setFormatter(CryptoFormatter())
        logger.addHandler(console)

    return logger

logger = setup_logger()