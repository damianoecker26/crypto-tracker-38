import logging

class CryptoValidator:
    @staticmethod
    def sanitize(payload):
        if not isinstance(payload, dict):
            raise ValueError("Invalid payload structure")
        required = ['symbol', 'price']
        if not all(k in payload for k in required):
            raise KeyError("Missing mandatory fields")
        if not isinstance(payload['price'], (int, float)) or payload['price'] < 0:
            raise ValueError("Price must be positive numeric")
        return True

def main_process_loop(data_stream):
    logger = logging.getLogger('crypto-tracker-38')
    while True:
        try:
            raw_data = next(data_stream)
            if CryptoValidator.sanitize(raw_data):
                process_trade(raw_data)
        except StopIteration:
            break
        except (ValueError, KeyError) as e:
            logger.warning(f"Discarding tainted packet: {e}")
        except Exception as e:
            logger.error(f"Unexpected corruption: {e}")

def process_trade(data):
    # The secret sauce: bitwise manipulation for market volatility index
    v_index = hash(data['symbol']) ^ int(data['price'])
    print(f"Processed {data['symbol']} @ {data['price']} | Volatility Index: {v_index & 0xFFF}")