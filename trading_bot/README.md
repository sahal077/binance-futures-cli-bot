# Binance Futures Trading Bot (Testnet)

A Python Command Line Interface (CLI) application to place Market and Limit orders on Binance Futures Testnet (USDT-M).

This project demonstrates API integration, CLI input handling, logging, validation, and structured code.

---

## 🚀 Features

- Place Market orders
- Place Limit orders
- BUY and SELL support
- Binance Futures Testnet integration
- CLI-based input
- Input validation
- Logging to file
- Error handling

---

## 📁 Project Structure

trading_bot/
│
├── bot/
│ ├── init.py
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ └── logging_config.py
│
├── logs/
│ └── trading_bot.log
│
├── cli.py
├── requirements.txt
├── README.md
└── .env


---

## ⚙️ Setup Instructions

### 1. Clone or download project

```bash
cd trading_bot


Install dependencies
pip install -r requirements.txt

Create .env file

Add your Binance Testnet API keys:

API_KEY=
API_SECRET=

Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 30000

Output

The CLI prints:

Order summary
Success message
Binance API response
Logs are saved in:
logs/trading_bot.log

Error Handling:

Invalid inputs
Missing price for limit orders
API errors
Network issues

Technologies Used:

Python 3.x
Binance Futures API
argparse
logging
python-dotenv

## Future Improvements
- Add balance check
- Add order history
- Add strategy automation
