import logging
from binance.exceptions import BinanceAPIException


class OrderManager:
    def __init__(self, client):
        self.client = client

    def place_market_order(self, symbol, side, quantity):
        try:
            logging.info(
                f"Placing MARKET order: {side} {quantity} {symbol}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logging.info(f"Response: {response}")
            return response

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e}")
            raise

        except Exception as e:
            logging.error(f"Unexpected Error: {e}")
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logging.info(
                f"Placing LIMIT order: {side} {quantity} {symbol} at {price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logging.info(f"Response: {response}")
            return response

        except BinanceAPIException as e:
            logging.error(f"Binance API Error: {e}")
            raise

        except Exception as e:
            logging.error(f"Unexpected Error: {e}")
            raise
        #42FTNqnDfKCRuXTiCU6rC2ayxV3qBJxus8blQTP2GRTIAQmaqE0x1y6K0PIaFXY3
        #uAq2yESLGPFznnVORm19vK0kXafrdkrl5fcL9fERiwhvkCSZeDUEoI4DmIEQjctX