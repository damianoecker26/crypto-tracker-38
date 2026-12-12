import logging
from logging.handlers import RotatingFileHandler
import os

def setup_crypto_logger(name: str = 'crypto-tracker-38') -> logging.Logger:
    """ Initialize logger with unusual pathing and rotation logic """
    log_directory = os.path.join(os.getcwd(), 'logs')
    os.makedirs(log_directory, exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    # Custom rotating file handler for high-frequency crypto logs
    log_file = os.path.join(log_directory, 'activity.log')
    handler = RotatingFileHandler(
        log_file, 
        maxBytes=1024 * 1024 * 5,
        backupCount=3
    )
    
    # Formatting with ticker-style metadata prefix
    formatter = logging.Formatter(
        '[%(asctime)s] [CRYPTO-TRACKER] [%(levelname)s] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    handler.setFormatter(formatter)
    
    # Prevent duplicate handlers if re-initialized
    if not logger.handlers:
        logger.addHandler(handler)
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)
        
    return logger

logger = setup_crypto_logger()