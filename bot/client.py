import time
from binance.client import Client
from binance.exceptions import BinanceAPIException
from .logging_config import setup_logger

logger = setup_logger()

class BinanceFuturesClient:

    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_order(self, symbol, side, order_type, quantity, price=None, stop_price=None):
        try:
            logger.info(
                f"Placing order | symbol={symbol} side={side} "
                f"type={order_type} qty={quantity} "
                f"price={price} stop_price={stop_price}"
            )

            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            elif order_type == "STOP_LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="STOP",
                    quantity=quantity,
                    price=price,
                    stopPrice=stop_price,
                    timeInForce="GTC"
                )

            else:
                raise ValueError("Unsupported order type")

            logger.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise

    def monitor_order(self, symbol, order, interval=3, max_checks=10):
        print("\nMonitoring order status...")

        # Regular order (MARKET / LIMIT)
        if "orderId" in order:
            order_id = order["orderId"]

            for _ in range(max_checks):
                try:
                    status = self.client.futures_get_order(
                        symbol=symbol,
                        orderId=order_id
                    )
                except BinanceAPIException as e:
                    if e.code == -2013:
                        print("Order no longer found. It may be filled or canceled.")
                        return {"orderId": order_id, "status": "UNKNOWN_OR_CLOSED"}
                    else:
                        raise

                current_status = status.get("status")
                print(f"Current Status: {current_status}")

                if current_status in ["FILLED", "CANCELED", "REJECTED"]:
                    return status

                time.sleep(interval)

            print("Monitoring timeout reached.")
            return status

        # Conditional order (STOP_LIMIT)
        elif "algoId" in order:
            algo_id = order["algoId"]

            for _ in range(max_checks):
                open_orders = self.client.futures_get_open_orders(symbol=symbol)

                active = any(
                    o.get("algoId") == algo_id for o in open_orders
                )

                print(
                    "Conditional order still active..."
                    if active
                    else "Conditional order no longer active."
                )

                if not active:
                    return {"algoId": algo_id, "status": "TRIGGERED_OR_CLOSED"}

                time.sleep(interval)

            print("Monitoring timeout reached.")
            return {"algoId": algo_id, "status": "TIMEOUT"}

        else:
            print("Unknown order structure.")
            return order
