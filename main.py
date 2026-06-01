
import argparse
import logging
from client import get_client

logging.basicConfig(
    filename="logs/trading.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

client = get_client()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    print("\nORDER SUMMARY")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type.upper() == "LIMIT":
        if args.price is None:
            raise ValueError("Price is required for LIMIT orders")

        print(f"Price: {args.price}")

        order = client.futures_create_order(
            symbol=args.symbol,
            side=args.side,
            type="LIMIT",
            quantity=args.quantity,
            price=args.price,
            timeInForce="GTC"
        )

    else:
        order = client.futures_create_order(
            symbol=args.symbol,
            side=args.side,
            type="MARKET",
            quantity=args.quantity
        )

    logging.info(order)

    print("\nORDER SUCCESSFUL")
    print("Order ID:", order.get("orderId"))
    print("Status:", order.get("status"))
    print("Executed Qty:", order.get("executedQty"))

except Exception as e:
    logging.error(str(e))
    print("\nORDER FAILED")
    print(e)