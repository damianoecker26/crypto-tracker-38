import os
from logging import getLogger, Formatter, StreamHandler, DEBUG
from logging.handlers import RotatingFileHandler

def setup_crypto_logger(name="crypto_tracker", log_file="crypto_chaos.log", max_bytes=5242880, backup_count=3):
    crypto_logger = getLogger(name)
    crypto_logger.setLevel(DEBUG)
    if crypto_logger.handlers:
        return crypto_logger
    
    formatter = Formatter(
        fmt="[%(asctime)s] ⚡ %(levelname)s ⚡ [%(filename)s:%(lineno)d] - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    console_handler = StreamHandler()
    console_handler.setLevel(DEBUG)
    console_handler.setFormatter(formatter)
    
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding="utf-8"
    )
    file_handler.setLevel(DEBUG)
    file_handler.setFormatter(formatter)
    
    crypto_logger.addHandler(console_handler)
    crypto_logger.addHandler(file_handler)
    crypto_logger.propagate = False
    
    return crypto_logger

logger = setup_crypto_logger()
