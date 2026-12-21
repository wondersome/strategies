# Volatility-managed portfolio: hold less stock after a wild month

Each month, scale SPY exposure by the inverse of last month's realized variance (capped at 1.5x), so the strategy has the same average risk as buy and hold.

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/the-do-less-strategy-hold-less-stock-when-markets-get-wild) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
