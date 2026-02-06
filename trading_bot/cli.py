import argparse

from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    logger = setup_logger()

    try:
        validate_inputs(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("⏳ Sending order to Binance testnet...")

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("✅ Order successful!")
        print(response)

        logger.info(f"Order placed: {response}")

    except Exception as e:
        print("❌ Error:", e)
        logger.error(str(e))


if __name__ == "__main__":
    main()
