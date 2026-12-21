# Multi-timeframe dual momentum across 8 ETFs

Each month, score 8 asset-class ETFs on 1-, 3- and 12-month momentum (ranked against each other), keep only those above their 200-day average, and hold the top 4 equally. Cash for any empty slot.

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/time-series-momentum-analysis-a-closer-look-with-python) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
