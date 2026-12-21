# The overnight effect

Split every SPY day into the overnight return (yesterday's close to today's open) and the intraday return (open to close), and compare the two.

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/spy-overnight-vs-intraday-returns-since-2000) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
