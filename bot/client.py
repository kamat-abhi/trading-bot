import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv

from bot.logging_config import get_logger

logger = get_logger(__name__)

load_dotenv()

FUTURES_TESTNET_URL = "https://testnet.binancefuture.com"

_client_instance = None


def get_client() -> Client:
    global _client_instance

    if _client_instance is not None:
        return _client_instance

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Missing BINANCE_API_KEY or BINANCE_API_SECRET in environment")
        raise EnvironmentError(
            "BINANCE_API_KEY and BINANCE_API_SECRET must be set in a .env file. "
            "See .env.example."
        )

    client = Client(api_key, api_secret)
    client.FUTURES_URL = FUTURES_TESTNET_URL + "/fapi"

    logger.info("Binance Futures Testnet client initialised")
    _client_instance = client
    return _client_instance


def send_order(symbol: str, side: str, order_type: str, quantity: float,
               price: float = None, stop_price: float = None) -> dict:
    client = get_client()

    order_params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC"

    elif order_type == "STOP":
        order_params["price"] = price
        order_params["stopPrice"] = stop_price
        order_params["timeInForce"] = "GTC"

    logger.info(f"Sending order request: {order_params}")

    try:
        response = client.futures_create_order(**order_params)
        logger.info(f"Order response received: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: status={e.status_code}, message={e.message}")
        raise

    except BinanceOrderException as e:
        logger.error(f"Binance order error: {e}")
        raise

    except Exception as e:
        logger.error(f"Network or unexpected error while sending order: {e}")
        raise
