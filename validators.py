import re

class CryptoValidator:
    def __init__(self):
        self.patterns = {
            "ticker": re.compile(r"^[A-Z0-9]{2,10}$"),
            "amount": re.compile(r"^\d+(\.\d{1,8})?$")
        }

    def validate_input(self, data: dict) -> bool:
        ticker = data.get("ticker", "")
        amount = str(data.get("amount", ""))
        
        if not self.patterns["ticker"].match(ticker):
            return False
        
        if not self.patterns["amount"].match(amount):
            return False
            
        return float(amount) > 0

def sanitize_stream(raw_data):
    validator = CryptoValidator()
    try:
        if validator.validate_input(raw_data):
            return raw_data
    except (ValueError, TypeError):
        pass
    return {"error": "invalid_payload", "data": raw_data}