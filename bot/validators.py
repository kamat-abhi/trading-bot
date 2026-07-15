from bot.logging_config import get_logger

logger = get_logger(__name__)

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP"}

class ValidationError(Exception):
    pass


def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValidationError(f"Invalid symbol: '{symbol}'. Example: BTCUSDT")
    return symbol.upper()

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValidationError(f"Invalid side: '{side}'. Must be one of {VALID_SIDES}")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type: '{order_type}'. Must be one of {VALID_ORDER_TYPES}"
        )
    return order_type

def validate_quantity(quantity: float) -> float:
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError(f"Quantity must be a number, got '{quantity}'")
    if quantity <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {quantity}")
    return quantity


def validate_price(price, order_type: str):
    if order_type in ("LIMIT", "STOP"):
        if price is None:
            raise ValidationError(f"Price is required for {order_type} orders")
        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValidationError(f"Price must be a number, got '{price}'")
        if price <= 0:
            raise ValidationError(f"Price must be greater than 0, got {price}")
        return price
    return None

def validate_stop_price(stop_price, order_type: str):
    if order_type == "STOP":
        if stop_price is None:
            raise ValidationError("stop_price is required for STOP orders")
        try:
            stop_price = float(stop_price)
        except (TypeError, ValueError):
            raise ValidationError(f"stop_price must be a number, got '{stop_price}'")
        if stop_price <= 0:
            raise ValidationError(f"stop_price must be greater than 0, got {stop_price}")
        return stop_price
    return None


def validate_order_input(symbol, side, order_type, quantity, price, stop_price=None):
    logger.debug(
        f"Validating input: symbol={symbol}, side={side}, "
        f"order_type={order_type}, quantity={quantity}, price={price}, "
        f"stop_price={stop_price}"
    )
    clean_symbol = validate_symbol(symbol)
    clean_side = validate_side(side)
    clean_order_type = validate_order_type(order_type)
    clean_quantity = validate_quantity(quantity)
    clean_price = validate_price(price, clean_order_type)
    clean_stop_price = validate_stop_price(stop_price, clean_order_type)

    return {
        "symbol": clean_symbol,
        "side": clean_side,
        "order_type": clean_order_type,
        "quantity": clean_quantity,
        "price": clean_price,
        "stop_price": clean_stop_price,
    }
