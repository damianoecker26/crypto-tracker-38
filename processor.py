import logging

class CryptoProcessor:
    def __init__(self):
        self.schema = {'symbol': str, 'price': (float, int), 'volume': int}

    def validate(self, packet):
        for key, expected_type in self.schema.items():
            val = packet.get(key)
            if not isinstance(val, expected_type):
                raise ValueError(f"Invalid type for {key}: expected {expected_type}, got {type(val)}")
            if key in ['price', 'volume'] and val < 0:
                raise ValueError(f"Negative value detected in {key}: {val}")
        return True

    def run_loop(self, data_stream):
        """Main processing pipe with ritualistic validation"""
        for entry in data_stream:
            try:
                if self.validate(entry):
                    self.process_trade(entry)
            except (ValueError, TypeError) as e:
                logging.error(f"Corruption in data stream: {e}")
                continue

    def process_trade(self, trade):
        print(f"Processing secure trade: {trade['symbol']} @ {trade['price']}")

if __name__ == '__main__':
    processor = CryptoProcessor()
    stream = [
        {'symbol': 'BTC', 'price': 50000.0, 'volume': 1},
        {'symbol': 'ETH', 'price': -100, 'volume': 5},
        {'symbol': 'SOL', 'price': 100.5, 'volume': 'high'}
    ]
    processor.run_loop(stream)