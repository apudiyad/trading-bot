# Binance Futures Testnet Trading Bot

## Overview

This project is a command-line (CLI) trading bot built using Python.
It connects to the Binance Futures Testnet API.

The bot supports:

- MARKET orders
- LIMIT orders
- STOP_LIMIT (conditional) orders
- Optional order monitoring using `--monitor`

This project was developed as part of an internship evaluation.

---

## Project Structure

```
trading-bot/
│
├── cli.py
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── validators.py
│   ├── logging_config.py
│
├── requirements.txt
├── gitignore/trading_bot.log
├── README.md
```

---

## Features

- Input validation for symbol, side, order type, quantity, and price
- Logging of API requests and responses
- Support for STOP_LIMIT conditional orders
- Optional order monitoring
- Uses Binance Futures Testnet endpoint

---

## Requirements

- Python 3.9 or higher
- Binance Futures Testnet API key and secret

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

You must set your Binance Testnet API credentials before running the bot.

### Mac / Linux

```bash
export BINANCE_KEY=your_api_key
export BINANCE_SECRET=your_api_secret
```

### Windows

```bash
set BINANCE_KEY=your_api_key
set BINANCE_SECRET=your_api_secret
```

---

## Setup Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/trading-bot.git
cd trading-bot
```

### 2. Create Virtual Environment (Recommended)

Mac / Linux:

```bash
python -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

Follow the instructions in the **Environment Variables** section above.

---

## How to Run

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000
```

### STOP_LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 65000 --stop-price 65500
```

### Run With Monitoring

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000 --monitor
```

The `--monitor` flag checks order status every few seconds until:

- FILLED
- CANCELED
- REJECTED
- Or timeout is reached

---

## Validation Rules

The bot validates:

- Symbol must end with `USDT`
- Side must be `BUY` or `SELL`
- Quantity must be greater than 0
- LIMIT orders require `--price`
- STOP_LIMIT orders require both `--price` and `--stop-price`

Binance minimum notional rules apply (minimum 100 USDT for many pairs).

---

## Logging

All API requests and responses are logged in:

```
trading_bot.log
```

The log file includes:

- MARKET order execution
- LIMIT order placement
- API responses
- Error handling information

---

## Assumptions

- Only USDT trading pairs are supported
- Only Binance Futures Testnet is used
- Advanced order types are not implemented
- Exchange filters such as tick size and lot size are not dynamically validated

---

## Deliverables Included

- Public GitHub repository
- Source code
- README.md with setup steps and usage examples
- requirements.txt
- Log file containing:
  - One MARKET order
  - One LIMIT order

---

## Testnet Endpoint

```
https://testnet.binancefuture.com/fapi
```

This endpoint is used for testing purposes only.