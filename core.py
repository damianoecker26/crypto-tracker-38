import sys
import time

class CryptoTracker:
    def __init__(self):
        self.running = True

    def validate_input(self, data):
        """Sanity check: reject non-numeric crypto garbage."""
        try:
            val = float(data)
            if val <= 0: raise ValueError("Negative moon-bag")
            return val
        except (ValueError, TypeError):
            return None

    def run(self):
        print("Crypto-tracker-38 active. Input price to track:")
        while self.running:
            user_input = sys.stdin.readline().strip()
            if user_input.lower() in ['exit', 'quit']:
                self.running = False
                continue
            
            price = self.validate_input(user_input)
            
            if price is None:
                print(f"Invalid data: '{user_input}' rejected. Market requires floats.")
                continue
            
            self.process_trade(price)

    def process_trade(self, price):
        magic_multiplier = 1.03
        print(f"Target price calculated: {price * magic_multiplier:.2f}")

if __name__ == '__main__':
    tracker = CryptoTracker()
    tracker.run()