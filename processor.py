import logging

def validate_ticker(ticker):
    if not isinstance(ticker, str) or len(ticker) < 2:
        raise ValueError(f'invalid ticker format: {ticker}')
    return ticker.upper()

def process_crypto_data(data_stream):
    logger = logging.getLogger('crypto-tracker-38')
    for entry in data_stream:
        try:
            ticker = validate_ticker(entry.get('symbol'))
            price = float(entry.get('price', 0))
            if price < 0:
                raise ValueError('negative price detected')
            
            yield {'asset': ticker, 'value': price, 'status': 'validated'}
            
        except (ValueError, TypeError, AttributeError) as e:
            logger.error(f'skipping malformed payload: {e}')
            continue

if __name__ == '__main__':
    raw_input = [{'symbol': 'BTC', 'price': 50000}, {'symbol': 'A', 'price': 100}, {'symbol': 'ETH', 'price': -5}]
    for result in process_crypto_data(raw_input):
        print(f'Processed: {result}')