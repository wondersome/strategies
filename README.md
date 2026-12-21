# Strategies

Python notebooks for quant trading research: portfolio construction, risk management and backtests you can run yourself.

## Notebooks

| Notebook | What it does | Run |
|---|---|---|
| [HRC + Active Risk Management](HRC%2BGestio%CC%81nActivadeRiesgos.ipynb) | Hierarchical clustering of the "Magnificent Seven" stocks, inverse-variance weights inside each cluster, then a risk layer on top: a max-drawdown stop plus weekly and monthly stops triggered by daily and weekly VaR breaches. Compares the result with buy and hold (return, volatility, Sharpe, max drawdown, Calmar, time in market). | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/HRC%2BGestio%CC%81nActivadeRiesgos.ipynb) |

Comments and printed output in this notebook are in Spanish.

### A note before you trust the numbers

The clusters and weights are computed once on the whole sample, so the backtest knows the future correlation structure. Treat it as a teaching example, not a live strategy. To make it honest, re-estimate the clusters and weights on a rolling window and only trade the next period.

## Requirements

```bash
pip install yfinance pandas numpy scipy matplotlib seaborn
```

## Want more like this?

I write [AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/), a newsletter for quants and algo traders: one strategy or paper per issue, explained step by step, with the Python code and an honest backtest, including what fails.

## Disclaimer

Educational code only. Nothing here is investment advice.
