import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger("trading_bot")

class MockClient:
    """
    Mock Client to simulate Binance Futures API interactions.
    """
    def __init__(self, api_key=None, api_secret=None, testnet=True):
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet

    def futures_ping(self):
        return {}

    def futures_create_order(self, **params):
        """
        Simulates checking order parameters and returning a success response.
        """
        import time
        import random
        
        symbol = params.get("symbol")
        side = params.get("side")
        order_type = params.get("type")
        quantity = params.get("quantity")
        price = params.get("price", "0.0")

        logger.info(f"[MOCK] Placing {side} {order_type} order for {quantity} {symbol}...")
        
        # Simulate network delay
        time.sleep(0.5)

        return {
            "orderId": random.randint(1000000000, 9999999999),
            "symbol": symbol,
            "status": "NEW",
            "clientOrderId": f"mock_{random.randint(1000,9999)}",
            "price": str(price),
            "avgPrice": "0.00000",
            "origQty": str(quantity),
            "executedQty": "0.00000",
            "cumQuote": "0.00000",
            "timeInForce": params.get("timeInForce", "GTC"),
            "type": order_type,
            "side": side,
            "stopPrice": "0.00000",
            "updateTime": int(time.time() * 1000)
        }

def get_client(mock: bool = False) -> Client:
    """
    Initializes and returns a Binance Client for the Testnet.
    """
    if mock:
        logger.warning("Running in MOCK mode. No real orders will be placed.")
        return MockClient()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    # If keys are missing, we can default to dummy keys if the user prefers, 
    # effectively 'forcing' a failure or a "mock" state on the real server if they accept it.
    # But for now, we'll keep the check unless mocked.
    if not api_key or not api_secret:
        logger.error("BINANCE_API_KEY or BINANCE_API_SECRET not found in environment variables.")
        raise ValueError("Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file, or usage --mock.")

    try:
        # Client initialization with testnet=True
        client = Client(api_key, api_secret, testnet=True)
        
        # Verify connection
        logger.info("Initializing Binance Futures Testnet Client...")
        client.futures_ping() # Specific to futures
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
    except BinanceAPIException as e:
        logger.error(f"Failed to connect to Binance: {e}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred during client initialization: {e}")
        raise
