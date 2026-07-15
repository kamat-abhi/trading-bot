from bot.client import send_order
from bot.logging_config import get_logger

logger = get_logger(__name__)

def print_order_summary(validated_input: dict):
    print("\n--- Order Request Summary ---")
    print(f"Symbol     : {validated_input['symbol']}")
    print(f"Side       : {validated_input['side']}")
    print(f"Order Type : {validated_input['order_type']}")
    print(f"Quantity   : {validated_input['quantity']}")
    if validated_input["order_type"] in ("LIMIT", "STOP"):
        print(f"Price      : {validated_input['price']}")
    if validated_input["order_type"] == "STOP":
        print(f"Stop Price : {validated_input['stop_price']}")
    print("------------------------------\n")


def print_order_response(response: dict):
    print("--- Order Response ---")
    print(f"Order ID     : {response.get('orderId')}")
    print(f"Status       : {response.get('status')}")
    print(f"Executed Qty : {response.get('executedQty')}")
    avg_price = response.get("avgPrice")
    if avg_price and float(avg_price) > 0:
        print(f"Avg Price    : {avg_price}")
    print("----------------------\n")


def place_order(validated_input: dict) -> dict:
    print_order_summary(validated_input)

    try:
        response = send_order(
            symbol=validated_input["symbol"],
            side=validated_input["side"],
            order_type=validated_input["order_type"],
            quantity=validated_input["quantity"],
            price=validated_input["price"],
            stop_price=validated_input["stop_price"],
        )
        print_order_response(response)
        print(f"✅ SUCCESS: Order placed on Binance Futures Testnet.\n")
        return response

    except Exception as e:
        print(f"❌ FAILED: Order was not placed. Reason: {e}\n")
        logger.error(f"place_order failed: {e}")
        raise
