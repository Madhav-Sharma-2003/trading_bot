import argparse
import sys
from bot.logging_config import setup_logger
from bot.client import get_client
from bot.validators import validate_inputs
from bot.orders import place_order

logger = setup_logger("cli")


def main():
    parser = argparse.ArgumentParser(
        description="Trading Bot - Binance Futures Testnet",
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument("--symbol",     required=True,  help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",       required=True,  help="BUY or SELL")
    parser.add_argument("--order-type", required=True,  help="MARKET, LIMIT, or STOP_MARKET", dest="order_type")
    parser.add_argument("--quantity",   required=True,  help="Order quantity e.g. 0.01")
    parser.add_argument("--price",      required=False, help="Price (required for LIMIT orders)", default=None)
    parser.add_argument("--stop-price", required=False, help="Stop price (required for STOP_MARKET orders)", default=None, dest="stop_price")

    args = parser.parse_args()

    logger.info(f"CLI input received: {vars(args)}")

    try:
        symbol, side, order_type, quantity, price, stop_price = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )
    except ValueError as e:
        logger.error(f"Validation failed: {e}")
        print(f"\nValidation Error: {e}")
        sys.exit(1)

    try:
        client = get_client()
        place_order(client, symbol, side, order_type, quantity, price, stop_price)
    except Exception as e:
        logger.error(f"Order failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()