import logging

logger = logging.getLogger("trading_bot")

def validate_positive_float(value, name="Value"):
    try:
        f_value = float(value)
        if f_value <= 0:
            raise ValueError(f"{name} must be greater than 0.")
        return f_value
    except ValueError:
        raise ValueError(f"{name} must be a valid number.")

def validate_side(side: str):
    if not side:
        raise ValueError("Side is required.")
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str):
    if not order_type:
        raise ValueError("Order type is required.")
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")
    return order_type

def validate_symbol(symbol: str):
    if not symbol or len(symbol) < 4:
        raise ValueError(f"Invalid symbol '{symbol}'.")
    return symbol.upper()
