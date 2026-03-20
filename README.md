# Binance Futures Trading Bot

A simplified Python application for placing orders on the Binance Futures Testnet (USDT-M).

## Image and Video
<img width="673" height="359" alt="image" src="https://github.com/user-attachments/assets/556ce56e-9482-4a78-9f67-ff58db7d1b86" />


https://github.com/user-attachments/assets/a1e80689-fb95-44c5-adb4-24ae15a6f6fe




## Features
- Place **MARKET**, **LIMIT**, and **STOP_LIMIT** orders.
- Support for **BUY** and **SELL** sides.
- Interactive CLI with input validation and order confirmation.
- Logging of all API requests, responses, and errors to `trading_bot.log`.
- Robust error handling for network issues and API errors.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet account and API credentials.

## Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Rishabh23112/Trading_Bot.git
   cd Trading_Bot
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file in the root directory and add your Binance Testnet API credentials:
   ```env
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

## Usage

Run the following command to start the interactive trading bot:

```bash
python cli.py
```

### Examples

#### Placing a MARKET Order
1. Select "MARKET" as the order type.
2. Enter the symbol (e.g., `BTCUSDT`).
3. Enter the quantity.
4. Confirm the order.

#### Placing a LIMIT Order
1. Select "LIMIT" as the order type.
2. Enter the symbol and side.
3. Enter the quantity and price.
4. Confirm the order.

## Troubleshooting

### "Margin is insufficient" (Error -2019)
If you encounter this error, it means your Testnet account does not have enough balance for the requested trade.
- **Solution**: Try a smaller quantity (e.g., `0.001` for BTCUSDT).
- **Recharge**: You can recharge your Testnet balance on the [Binance Futures Testnet](https://testnet.binancefuture.com/) dashboard by clicking the "Faucet" or "Transfer" buttons.

## Project Structure
- `bot/`: Core logic and client wrappers.
  - `client.py`: Binance API client initialization.
  - `orders.py`: Order placement logic.
  - `validators.py`: Input validation functions.
  - `logger.py`: Logging configuration.
- `cli.py`: Interactive CLI entry point.
- `.env`: Environment variables.
- `trading_bot.log`: Log file for tracking operations.

## Assumptions
- The bot is configured for the **Binance Futures Testnet** environment by default.
- Only USDT-M futures are supported.
- `python-binance` library is used for API interactions.
