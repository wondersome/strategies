# Pairs trading: Coca-Cola vs PepsiCo

Trade the spread between two stocks that move together: when it stretches 2 standard deviations from normal, bet on it coming back; exit near the mean.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/06-pairs-trading-ko-pep/notebook.ipynb)

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

Or open `notebook.ipynb` in Colab or Kaggle and run all cells.

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/a-robust-pairs-trading-strategy-with-ko-and-pep-in-python) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
