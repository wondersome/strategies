# Confidence-scored hammer candle + RSI mean reversion on Tesla (TSLA)

Score every candle from 0 to 1 on how much it looks like a hammer (long lower wick, body near the top, small upper wick). Buy a strong hammer when RSI says oversold; exit on an RSI bounce, a profit target or after a set number of days.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/11-hammer-rsi-mean-reversion/notebook.ipynb)

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

Or open `notebook.ipynb` in Colab or Kaggle and run all cells.

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/risk-aware-hammer-rsi-mean-reversion-trading-strategy-grid-search-backtesting-and-walk-forward-optim) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
