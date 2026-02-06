from bot.client import get_client


def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()

    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    order = client.futures_create_order(**params)
    return order
