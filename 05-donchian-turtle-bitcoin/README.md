# Donchian channel breakout (the Turtle system) on Bitcoin

Buy a close above the 20-day high; sell a close below the 10-day low or a 3x ATR trailing stop.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/05-donchian-turtle-bitcoin/notebook.ipynb) [![Kaggle](https://kaggle.com/static/images/open-in-kaggle.svg)](https://www.kaggle.com/code/ayrat444/turtle-trading-donchian-breakout-on-bitcoin)

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

Or open `notebook.ipynb` in Colab or Kaggle and run all cells.

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/the-simplest-trend-following-system-ever-built-still-turned-1-into-150-on-bitcoin-here-s-the-full-ba) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
