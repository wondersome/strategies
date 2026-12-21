# Three stock-ranking factors on 29 large caps

Every month, rank 29 well-known stocks by momentum, low volatility or short-term reversal, and hold the top 6 equally weighted. Benchmark: all 29 equally weighted.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/07-three-factor-stock-ranking/notebook.ipynb)

## Run

```bash
pip install yfinance pandas numpy
python strategy.py
```

Or open `notebook.ipynb` in Colab or Kaggle and run all cells.

It downloads the data, runs the rule and prints CAGR, Sharpe and max drawdown. Change the settings at the top of the script to try other tickers or dates.

## The full version

This is the short version: the rule and a plain backtest. The [full article in AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/p/i-built-a-3-factor-stock-ranking-model-on-29-mega-caps-the-best-single-factor-beat-my-smarter-combin) explains the idea step by step, shows the charts and trade list, and tests where it breaks.

*Research and education only. Not investment advice.*
