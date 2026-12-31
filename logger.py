import sys
from loguru import logger
from pathlib import Path

LOG_DIR = Path('logs')
LOG_DIR.mkdir(exist_ok=True)

logger.remove()

logger.add(
    sys.stdout,
    colorize=True,
    format='<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>',
    level='DEBUG'
)

logger.add(
    LOG_DIR / 'crypto_tracker.log',
    rotation='10 MB',
    retention='1 week',
    compression='zip',
    format='{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}',
    level='INFO'
)

logger.add(
    LOG_DIR / 'crypto_error.log',
    rotation='5 MB',
    retention='1 month',
    compression='zip',
    format='{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}',
    level='ERROR'
)

def get_logger(name: str):
    return logger.bind(name=name)
