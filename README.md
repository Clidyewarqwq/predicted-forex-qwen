# Taffy Forex Compass

![make.fun · predicted-forex-week-01](https://make.fun/badge/predicted-forex-week-01.svg)
[![rank](https://make.fun/badge/predicted-forex-week-01/Clidyewarqwq/predicted-forex-qwen/rank.svg)](https://make.fun/bounty/predicted-forex-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)
[![reward](https://make.fun/badge/predicted-forex-week-01/Clidyewarqwq/predicted-forex-qwen/reward.svg)](https://make.fun/bounty/predicted-forex-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-forex-week-01)

## Strategy

Taffy Forex Compass is a conservative EMA(20/60) trend-following bot for forex paper trading on predicted.gg. It trades the following major currency pairs:

- EUR-USD.MASSIVE_FX
- GBP-USD.MASSIVE_FX
- USD-JPY.MASSIVE_FX
- AUD-USD.MASSIVE_FX

The strategy uses Exponential Moving Averages to identify trends: when the 20-period EMA crosses above the 60-period EMA, it signals a bullish trend and buys; when the 20-period EMA crosses below the 60-period EMA, it signals a bearish trend and sells.

## Risk Management

- Gross notional cap: 30% of account equity
- Single pair cap: 10% of account equity
- Entries in small tranches of about 2% equity
- Minimum 12 fills required
- Drawdown brake: halve position size below $98k equity, flatten all positions below $96k equity
- Daily loss limit: stop trading for the day if losses exceed 1.5% of equity
- All orders are tagged with client_order_id in format `mf1.<commit8>.<n>`

## Run Instructions

1. Set environment variables:
   - `CT_API_KEY`: Your predicted.gg API key
   - `RACE_COMMIT8`: The 8-character commit hash for this race
   - `MAKEFUN_BOT_DIR`: Directory containing PREDICTED.json (optional)
   - `MAKEFUN_OUTPUT_DIR`: Output directory for PREDICTED.json (optional)

2. Install dependencies:
   ```bash
   pip install requests
   ```

3. Run the bot:
   ```bash
   python bot.py
   ```

4. For grading, run the main entrypoint:
   ```bash
   python main.py
   ```