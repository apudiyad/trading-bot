def validate_inputs(symbol, side, order_type, quantity, price=None, stop_price=None):

    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        if price <= 0:
            raise ValueError("Price must be greater than 0")

    if order_type == "STOP_LIMIT":
        if price is None:
            raise ValueError("Price is required for STOP_LIMIT orders")
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_LIMIT orders")

        if price <= 0:
            raise ValueError("Price must be greater than 0")
        if stop_price <= 0:
            raise ValueError("Stop price must be greater than 0")
