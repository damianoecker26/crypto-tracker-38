import logging
from logging.handlers import RotatingFileHandler
import sys
import os

def get_crypto_logger(name='crypto-tracker-38', log_file='crypto.log'):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

    # Console stream for instant feedback
    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(formatter)
    
    # Rotating file handler (5MB per file, keeping 3 backups)
    rotation = RotatingFileHandler(
        log_file, 
        maxBytes=5 * 1024 * 1024, 
        backupCount=3
    )
    rotation.setFormatter(formatter)

    logger.addHandler(console)
    logger.addHandler(rotation)
    
    return logger

# Instantiate for global use within the tracker
crypto_logger = get_crypto_logger()