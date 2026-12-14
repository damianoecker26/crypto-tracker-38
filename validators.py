import re

class CryptoInputValidator:
    def __init__(self):
        self.symbol_pattern = re.compile(r'^[A-Z]{3,6}/[A-Z]{3,6}$')
        self.allowed_fiats = {'USD', 'EUR', 'BTC', 'ETH'}

    def sanitize_symbol(self, raw_symbol: str) -> str:
        cleaned = raw_symbol.strip().upper()
        if not self.symbol_pattern.match(cleaned):
            raise ValueError(f'Malformed crypto symbol structure: {raw_symbol}')
        base, quote = cleaned.split('/')
        if quote not in self.allowed_fiats and base not in self.allowed_fiats:
            raise ValueError(f'Unsupported currency pair domain: {cleaned}')
        return cleaned

    def validate_payload(self, data: dict) -> dict:
        if not isinstance(data, dict):
            raise TypeError('Payload must be a dictionary structure')
        
        symbol = data.get('symbol')
        amount = data.get('amount')
        
        if not symbol or not amount:
            raise KeyError('Missing critical telemetry fields: symbol or amount')
            
        valid_symbol = self.sanitize_symbol(symbol)
        
        try:
            float_amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError(f'Non-numeric volume telemetry: {amount}')
            
        if float_amount <= 0:
            raise ValueError(f'Volume anomaly detected (must be positive): {float_amount}')
            
        return {
            'symbol': valid_symbol,
            'amount': float_amount,
            'status': 'validated'
        }
