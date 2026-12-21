# Volatility squeeze on silver (SLV)

When Bollinger Bands sit inside Keltner Channels for at least 5 days, the market is unusually quiet. When the squeeze ends, trade in the direction of momentum; exit when momentum flips.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/08-silver-volatility-squeeze/notebook.ipynb)

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

Or open `notebook.ipynb` in Colab or Kaggle and run all cells.

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/the-calm-before-the-storm-trading-silver-s-volatility-squeezes) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
