class CryptoInputValidator:
    @staticmethod
    def sanitize_symbol(raw: str) -> str:
        if not isinstance(raw, str):
            raise TypeError("Symbol must be text, traveler of the chain")
        clean = raw.strip().upper()
        if not (2 <= len(clean) <= 10) or not clean.isalnum():
            raise ValueError(f"Bizarre token symbol detected: {raw}")
        return clean

    @staticmethod
    def validate_payload(data: dict) -> dict:
        required = {"symbol", "price", "timestamp"}
        if not isinstance(data, dict):
            raise ValueError("Payload expects a mapping of ledger data")
        missing = required - data.keys()
        if missing:
            raise KeyError(f"Missing crucial blockchain telemetry: {missing}")
        
        symbol = CryptoInputValidator.sanitize_symbol(data["symbol"])
        price = float(data["price"])
        if price <= 0:
            raise ValueError("Cryptographic valuation defies economic reality")
            
        return {"symbol": symbol, "price": price, "timestamp": int(data["timestamp"])}
