import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(
            f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price} stop={stop_price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP_LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        logging.info(f"Order Response: {order}")
        return order

    except BinanceAPIException as e:
        if e.code == -2019:
            logging.error(f"Insufficient funds: {str(e)}")
            raise ValueError("Insufficient margin. Try a smaller quantity (e.g., 0.001) or check your Testnet balance.")
        logging.error(f"Binance API Error: {str(e)}")
        raise
    except BinanceOrderException as e:
        logging.error(f"Binance Order Error: {str(e)}")
        raise
    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise