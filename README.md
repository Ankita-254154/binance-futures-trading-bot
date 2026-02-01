# Binance Futures Trading Bot (Testnet)

A Python-based CLI trading bot for placing orders on Binance Futures Testnet.

## Features

- Place MARKET and LIMIT orders.
- Supports BUY and SELL sides.
- Validates user input.
- Logs all activities to `trading_bot.log`.
- Clean CLI output using `rich`.

## Requirements

- Python 3.8+
- Binance Futures Testnet Account

## Setup

1. **Clone the repository** (or unzip the folder).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure API Keys**:
   - Rename `.env.example` to `.env`.
   - Add your Binance Testnet API Key and Secret.
   ```
   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret
   ```

## Usage

Run the bot using the command line interface.

### Arguments

- `--symbol`: Trading pair (e.g., BTCUSDT)
- `--side`: BUY or SELL
- `--type`: MARKET or LIMIT
- `--quantity`: Amount to trade
- `--price`: Price (Required for LIMIT orders)

### Examples

**Market Buy Order (Mock):**

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --mock
```

**Limit Sell Order (Mock):**

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000 --mock
```

## UI (Web Interface)

To use the graphical interface:

```bash
python -m streamlit run app.py
```

_Note: If `streamlit` is not recognized, using `python -m streamlit` ensures it runs using the installed Python module._

This will open a dashboard in your browser where you can toggle Mock Mode, view logs, and place orders interactively.

## Logs

Logs are stored in `trading_bot.log` in the same directory.
