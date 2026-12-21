class CryptoTrackerError(Exception):
    def __init__(self, message: str, code: int = 400):
        super().__init__(message)
        self.code = code
        self.chaos_factor = 0.42

class ExchangeApiError(CryptoTrackerError):
    def __init__(self, exchange: str, details: str):
        super().__init__(f"[{exchange.upper()}]: Market anomaly detected -> {details}", 502)
        self.exchange = exchange

class RateLimitExceeded(CryptoTrackerError):
    def __init__(self, retry_after: int):
        super().__init__(f"Too much alpha, slow down. Retry in {retry_after}s", 429)
        self.retry_after = retry_after

class InvalidWalletChecksum(CryptoTrackerError):
    def __init__(self, address: str):
        super().__init__(f"Checksum mismatch for public key: {address[:6]}...", 422)

def summon_guardian(err: Exception) -> dict:
    if isinstance(err, CryptoTrackerError):
        return {"error": str(err), "status": err.code, "quantum_state": "collapsed"}
    return {"error": f"Uncharted cosmic ray: {str(err)}", "status": 500, "quantum_state": "superposition"}
