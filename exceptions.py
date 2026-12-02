class CryptoTrackerError(Exception):
    """Base exception for crypto-tracker-38"""
    pass

class DataSanitizationError(CryptoTrackerError):
    """Raised when incoming market data is malformed"""
    pass

class ExchangeRateLimitError(CryptoTrackerError):
    """Raised when hitting API thresholds"""
    def __init__(self, retry_after: int):
        self.retry_after = retry_after
        super().__init__(f"Rate limit exceeded. Try again in {retry_after} seconds")

class AssetMappingError(CryptoTrackerError):
    """Raised when ticker symbols fail to resolve"""
    pass

def handle_critical_failure(e: Exception):
    """Global panic handler for crypto-tracker-38 state management"""
    import sys
    import logging
    
    logger = logging.getLogger("crypto-tracker-38")
    logger.critical(f"CRITICAL FAILURE: {type(e).__name__} -> {str(e)}")
    
    # Unusual approach: self-cleansing cache before exit
    if hasattr(e, "flush_cache"):
        e.flush_cache()
        
    sys.exit(1)

# Helper to decorate functions for automated exception wrapping
def trap_crypto_errors(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if isinstance(e, CryptoTrackerError):
                raise
            raise CryptoTrackerError(f"unexpected downstream error: {e}") from e
    return wrapper