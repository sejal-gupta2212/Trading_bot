import argparse
import logging

from client import BinanceFuturesClient
from orders import OrderManager
from validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from logging_config import setup_logger

def print_order_response(response):
    print("\n===== ORDER RESPONSE =====")

    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Quantity: {response.get('executedQty')}")

    avg_price = response.get('avgPrice', 'N/A')
    print(f"Average Price: {avg_price}")

    print("===========================\n")


# Setup logging
setup_logger()


# Argument parser
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument("--symbol", required=True, help="Trading symbol")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()


try:
    # Validate inputs
    validate_symbol(args.symbol)
    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)
    validate_price(args.type, args.price)

    # Create client
    client = BinanceFuturesClient().get_client()

    # Create order manager
    order_manager = OrderManager(client)

    # Print order summary
    print("\n===== ORDER SUMMARY =====")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type.upper() == "LIMIT":
        print(f"Price: {args.price}")

    print("=========================\n")

    # Place order
    if args.type.upper() == "MARKET":

        response = order_manager.place_market_order(
            symbol=args.symbol.upper(),
            side=args.side.upper(),
            quantity=args.quantity
        )

    else:

        response = order_manager.place_limit_order(
            symbol=args.symbol.upper(),
            side=args.side.upper(),
            quantity=args.quantity,
            price=args.price
        )

    # Print response
    print_order_response(response)

    print("Order placed successfully")

except Exception as e:
    logging.error(f"Application Error: {e}")
    print(f"Error: {e}")