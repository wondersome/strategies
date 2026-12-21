# KAMA: Kaufman's Adaptive Moving Average on Oracle (ORCL)

KAMA moves fast when price trends cleanly and almost stops when price is noisy. Hold the stock while the close is above KAMA, cash otherwise.

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/kama-kaufman-adaptive-moving-average-strategy-python) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
