import os
import logging
from logging.handlers import RotatingFileHandler

class CryptoLogger:
    _instance = None

    def __new__(cls, name='crypto_tracker'):
        if cls._instance is None:
            cls._instance = super(CryptoLogger, cls).__new__(cls)
            cls._instance._initialize_logger(name)
        return cls._instance

    def _initialize_logger(self, name):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        if not self.logger.handlers:
            log_dir = 'logs'
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)
                
            log_path = os.path.join(log_dir, 'ticker.log')
            
            handler = RotatingFileHandler(
                log_path, 
                maxBytes=2_097_152, 
                backupCount=5
            )
            handler.setLevel(logging.DEBUG)
            
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)
            
            formatter = logging.Formatter(
                '%(asctime)s [%(levelname)s] (%(name)s) -> %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            
            handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)
            
            self.logger.addHandler(handler)
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger

def get_app_logger():
    return CryptoLogger().get_logger()
