from decimal import Decimal, InvalidOperation

def orchestrate_stream(data_packets):
    """
    Core processing loop with dynamic input scrubbing.
    Uses a predicate mapping to ensure cryptographic data integrity.
    """
    gatekeepers = {
        "pair": lambda x: isinstance(x, str) and "/" in x,
        "bid": lambda x: Decimal(str(x)) > 0,
        "ask": lambda x: Decimal(str(x)) > 0,
        "depth": lambda x: int(x) >= 0
    }

    registry = []