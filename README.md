# Simplified Trading Bot — Binance Futures Testnet (USDT-M)

A command-line Python application that places MARKET and LIMIT orders on
Binance Futures Testnet, with structured logging and input validation.

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py           # Binance API wrapper (the only file that talks to Binance)
    orders.py            # Order placement logic + formatted output
    validators.py         # CLI input validation
    logging_config.py      # Central logging setup
  logs/
    trading_bot.log       # Generated automatically at runtime
  .env.example
  cli.py               # Command-line entry point (argparse)
  requirements.txt
  README.md
```

## Setup

1. **Create a Binance Futures Testnet account**
   - Go to https://testnet.binancefuture.com and log in with GitHub.
   - Generate an API Key and Secret from the testnet dashboard.

2. **Clone this repo and install dependencies**
   ```bash
   git clone https://github.com/kamat-abhi/trading-bot.git
   cd trading_bot
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure your API credentials**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and paste in your testnet API key/secret:
   ```
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here
   ```

## How to Run

```bash
# MARKET order (BUY)
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

# LIMIT order (SELL)
python cli..py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

# STOP order
python cli.py --symbol BTCUSDT --side SELL --type STOP --quantity 0.01 --price 57900 --stop-price 58000
```
You'll be asked to confirm (`Proceed? (y/n)`) before the order is actually sent.

### Interactive mode (bonus: enhanced CLI UX)

Run with no flags at all to be walked through the order step by step:

```bash
python cli.py
```

Each run prints:
- The order request summary
- The order response (orderId, status, executedQty, avgPrice)
- A success/failure message

All requests, responses, and errors are also written to `logs/trading_bot.log`.

## Bonus Features Implemented

1. **Third order type — Stop-Limit (STOP)**: requires both `--price` (the
   limit price once triggered) and `--stop-price` (the trigger price).
2. **Enhanced CLI UX**: a confirmation prompt before any order is sent, and
   an interactive input mode when no flags are provided.

## Error Handling

- **Invalid input** (bad symbol, wrong side, missing price for LIMIT, etc.)
  is caught in `validators.py` before any network call is made.
- **Binance API errors** (e.g. invalid symbol, insufficient balance) are
  caught in `client.py` and logged with the exact Binance error message.
- **Network failures** (timeouts, connection errors) are caught separately
  and logged, so the user gets a clear failure message either way.
