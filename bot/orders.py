import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.validators import validate_side, validate_order_type, validate_positive_float, validate_symbol

logger = logging.getLogger("trading_bot")

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Places an order on Binance Futures Testnet.
    """
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_positive_float(quantity, "Quantity")
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            price = validate_positive_float(price, "Price")
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good Till Cancelled is standard for Limit

        logger.info(f"Sending order request: {params}")
        
        # Execute order
        # client.futures_create_order handles the signing and request
        response = client.futures_create_order(**params)
        
        logger.info(f"Order executed successfully: {response.get('orderId')}")
        return response

    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        # Re-raise to let CLI handle user feedback
        raise
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: Code {e.code}, Message: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected Error placing order: {e}")
        raise
