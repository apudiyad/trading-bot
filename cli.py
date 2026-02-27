import argparse
import os
import sys
from bot.client import BinanceFuturesClient
from bot.validators import validate_inputs

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop-price", type=float)
    parser.add_argument("--monitor", action="store_true")

    args = parser.parse_args()

    try:
        # Normalize input
        symbol = args.symbol.upper()
        side = args.side.upper()
        order_type = args.type.upper()
        quantity = args.quantity
        price = args.price
        stop_price = args.stop_price
        monitor = args.monitor

        api_key = os.getenv("BINANCE_KEY")
        api_secret = os.getenv("BINANCE_SECRET")

        if not api_key or not api_secret:
            raise ValueError(
                "Environment variables BINANCE_KEY and BINANCE_SECRET must be set."
            )

        validate_inputs(
            symbol,
            side,
            order_type,
            quantity,
            price,
            stop_price
        )

        client = BinanceFuturesClient(api_key, api_secret)

        print("\nOrder Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if price is not None:
            print(f"Price: {price}")

        if stop_price is not None:
            print(f"Stop Price: {stop_price}")

        order = client.place_order(
            symbol,
            side,
            order_type,
            quantity,
            price,
            stop_price
        )

        print("\nOrder Response:")

        if "orderId" in order:
            print(f"Order ID: {order.get('orderId')}")
            print(f"Status: {order.get('status')}")
            print(f"Executed Qty: {order.get('executedQty')}")
            print(f"Avg Price: {order.get('avgPrice')}")

        elif "algoId" in order:
            print(f"Algo ID: {order.get('algoId')}")
            print(f"Algo Status: {order.get('algoStatus')}")
            print(f"Trigger Price: {order.get('triggerPrice')}")
            print(f"Limit Price: {order.get('price')}")

        else:
            print("Unknown response format:")
            print(order)

        if monitor:
            final_status = client.monitor_order(symbol, order)
            print("\nFinal Status:")
            print(final_status)

    except Exception as e:
        print(f"\nOrder failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
