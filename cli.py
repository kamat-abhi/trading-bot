import argparse
import sys

from bot.validators import validate_order_input, ValidationError
from bot.orders import place_order
from bot.logging_config import get_logger

logger = get_logger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Simplified Trading Bot — Binance Futures Testnet (USDT-M)"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"],
                         help="Order side")
    parser.add_argument("--type", required=True, dest="order_type",
                         choices=["MARKET", "LIMIT", "STOP", "market", "limit", "stop"],
                         help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", required=False, type=float, default=None,
                         help="Limit price (required for LIMIT and STOP orders)")
    parser.add_argument("--stop-price", required=False, type=float, default=None,
                         dest="stop_price",
                         help="Trigger price (required only for STOP orders)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        validated = validate_order_input(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )
        place_order(validated)

    except ValidationError as e:
        print(f"❌ Invalid input: {e}")
        logger.warning(f"Validation failed: {e}")
        sys.exit(1)

    except Exception as e:
        print(f"❌ An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
