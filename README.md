Binance Futures Trading Bot

A simple Python-based Binance Futures Testnet trading bot that allows users to place Market and Limit orders through the Binance API.

Features

- Connects to Binance Futures Testnet
- Loads API credentials securely from a ".env" file
- Supports Market Orders
- Supports Limit Orders
- Logs order activity to a file
- Command-line interface using argparse

Project Structure

trading-bot/
│
├── main.py
├── client.py
├── .env
├── requirements.txt
├── README.md
│
└── logs/
    └── trading.log

Installation

Clone the Repository

git clone https://github.com/YOUR_USERNAME/trading-bot.git
cd trading-bot

Install Dependencies

pip install -r requirements.txt

Create Environment Variables

Create a ".env" file in the project root:

API_KEY=your_api_key
API_SECRET=your_api_secret

Binance Futures Testnet

Generate API keys from Binance Futures Testnet and add them to the ".env" file.

Usage

Place a Market Order

py main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Place a Limit Order

py main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000

Example Output

ORDER SUMMARY

Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

ORDER SUCCESSFUL
Order ID: 123456789
Status: FILLED
Executed Qty: 0.001

Logging

All order activity is stored in:

logs/trading.log

Technologies Used

- Python
- Binance API
- python-binance
- python-dotenv
- argparse
- logging

Disclaimer---
This project is intended for educational purposes and uses Binance Futures Testnet. Do not use real funds without understanding the risks of algorithmic trading.