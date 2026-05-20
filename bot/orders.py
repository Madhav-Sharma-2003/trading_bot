from binance.exceptions import BinanceAPIException
from bot.logging_config import setup_logger

logger = setup_logger("orders")


def place_order(client, symbol: str, side: str, order_type: str,
                quantity: float, price: float = None, stop_price: float = None) -> dict:
    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        if order_type == "STOP_MARKET":
            params["stopPrice"] = stop_price

        logger.info(f"Placing order | Request: {params}")
        print("\n--- Order Request Summary ---")
        for k, v in params.items():
            print(f"  {k}: {v}")

        response = client.futures_create_order(**params)
        logger.info(f"Order response: {response}")

        print("\n--- Order Response ---")
        print(f"  Order ID     : {response.get('orderId', 'N/A')}")
        print(f"  Status       : {response.get('status', 'N/A')}")
        print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
        print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")
        print(f"  Symbol       : {response.get('symbol', 'N/A')}")
        print(f"  Side         : {response.get('side', 'N/A')}")
        print(f"  Type         : {response.get('type', 'N/A')}")
        if order_type == "STOP_MARKET":
         print(f"  Stop Price   : {response.get('stopPrice', 'N/A')}")
        print("\nOrder placed successfully.")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e.status_code} - {e.message}")
        print(f"\nError: {e.message} (Code: {e.status_code})")
        raise

    except Exception as e:
        logger.error(f"Unexpected error while placing order: {str(e)}")
        print(f"\nError: {str(e)}")
        raise