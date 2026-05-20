# Trading Bot — Binance Futures Testnet

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M).


## Project Structure
trading_bot/
bot/
init.py
client.py          # Binance testnet client wrapper
orders.py          # Order placement logic
validators.py      # Input validation
logging_config.py  # Logging setup
cli.py               # CLI entry point
.env                 # API credentials (not committed)
requirements.txt
README.md


## Setup Steps

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/trading_bot.git
cd trading_bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Create `.env` file in root folder
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret

> Get your API credentials from: https://testnet.binancefuture.com

### 4. Run the bot
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```


## How to Run — Examples

### Market Order (BUY)
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

### Market Order (SELL)
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type MARKET --quantity 0.01
```

### Limit Order (BUY)
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.01 --price 80000
```

### Limit Order (SELL)
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 150000
```
### Stop Market Order (BUY)
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type STOP_MARKET --quantity 0.01 --stop-price 110000
```

## CLI Arguments

| Argument       | Required | Description                        |
|----------------|----------|------------------------------------|
| `--symbol`     | Yes      | Trading pair e.g. BTCUSDT          |
| `--side`       | Yes      | BUY or SELL                        |
| `--order-type` | Yes      | MARKET or LIMIT                    |
| `--quantity`   | Yes      | Order quantity e.g. 0.01           |
| `--price`      | No*      | Required for LIMIT orders          |
| `--order-type` | Yes      | MARKET, LIMIT, or STOP_MARKET     |
| `--stop-price` | No*      | Required for STOP_MARKET orders   |


## Validation Rules

- Symbol must be alphanumeric (e.g. BTCUSDT)
- Side must be BUY or SELL
- Order type must be MARKET or LIMIT
- Quantity must be greater than 0
- Price is required for LIMIT orders and must be greater than 0
- Stop price is required for STOP_MARKET orders and must be greater than 0

## Logging

All API requests, responses, and errors are logged to:
logs/trading_bot.log

- File logs: DEBUG level and above
- Console: WARNING level and above
- Log rotation: 5MB max per file, 3 backups kept


## Assumptions

- Only USDT-M Futures Testnet is supported
- Minimum order quantity depends on Binance symbol rules (e.g. 0.001 BTC for BTCUSDT)
- LIMIT orders use GTC (Good Till Cancelled) time-in-force by default
- No real funds are used — testnet only


## Requirements
python-binance==1.0.19
python-dotenv==1.0.0
typer==0.12.3
rich==13.7.1
