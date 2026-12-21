# Strategies

Short, runnable versions of the trading strategies from [AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/), a newsletter for quants and algo traders. Each folder holds one strategy: the rule in plain words and one Python script that downloads the data and backtests it.

The scripts are deliberately short. The full article for each one explains the idea step by step, shows the charts and tests where the strategy breaks.

## Strategies

| Strategy | The rule in one line | Full write-up |
|---|---|---|
| [RSI(2) + Bollinger Band mean reversion](01-rsi2-bollinger-mean-reversion/) | Buy a sharp dip inside an uptrend, sell on the bounce. | [Article](https://algoedgeinsights.beehiiv.com/p/i-backtested-the-classic-rsi-2-mean-reversion-strategy-on-26-years-of-spy-181-trades-82-win-rate-her) |
| [50-day WMA trend filter + ATR volatility filter](02-wma50-atr-volatility-filter/) | Hold the market only when price is above a rising 50-day weighted moving average and volatility is not unusually high. | [Article](https://algoedgeinsights.beehiiv.com/p/why-the-50-day-wma-dominates-a-quantitative-risk-return-analysis) |
| [Turn-of-the-month effect](03-turn-of-month-effect/) | Hold SPY only on the last 3 and the first 3 trading days of each month, cash otherwise. | [Article](https://algoedgeinsights.beehiiv.com/p/the-turn-of-the-month-effect-is-real-i-tested-it-on-26-years-of-spy-to-prove-it) |
| [The overnight effect](04-overnight-effect/) | Split every SPY day into the overnight return (yesterday's close to today's open) and the intraday return (open to close), and compare the two. | [Article](https://algoedgeinsights.beehiiv.com/p/spy-overnight-vs-intraday-returns-since-2000) |
| [Donchian channel breakout (the Turtle system) on Bitcoin](05-donchian-turtle-bitcoin/) | Buy a close above the 20-day high; sell a close below the 10-day low or a 3x ATR trailing stop. | [Article](https://algoedgeinsights.beehiiv.com/p/the-simplest-trend-following-system-ever-built-still-turned-1-into-150-on-bitcoin-here-s-the-full-ba) |
| [Pairs trading: Coca-Cola vs PepsiCo](06-pairs-trading-ko-pep/) | Trade the spread between two stocks that move together: when it stretches 2 standard deviations from normal, bet on it coming back; exit near the mean. | [Article](https://algoedgeinsights.beehiiv.com/p/a-robust-pairs-trading-strategy-with-ko-and-pep-in-python) |
| [Three stock-ranking factors on 29 large caps](07-three-factor-stock-ranking/) | Every month, rank 29 well-known stocks by momentum, low volatility or short-term reversal, and hold the top 6 equally weighted. | [Article](https://algoedgeinsights.beehiiv.com/p/i-built-a-3-factor-stock-ranking-model-on-29-mega-caps-the-best-single-factor-beat-my-smarter-combin) |
| [Volatility squeeze on silver (SLV)](08-silver-volatility-squeeze/) | When Bollinger Bands sit inside Keltner Channels for at least 5 days, the market is unusually quiet. | [Article](https://algoedgeinsights.beehiiv.com/p/the-calm-before-the-storm-trading-silver-s-volatility-squeezes) |
| [Volatility-managed portfolio: hold less stock after a wild month](09-volatility-managed-portfolio/) | Each month, scale SPY exposure by the inverse of last month's realized variance (capped at 1.5x), so the strategy has the same average risk as buy and hold. | [Article](https://algoedgeinsights.beehiiv.com/p/the-do-less-strategy-hold-less-stock-when-markets-get-wild) |
| [KAMA: Kaufman's Adaptive Moving Average on Oracle (ORCL)](10-kama-adaptive-moving-average/) | KAMA moves fast when price trends cleanly and almost stops when price is noisy. | [Article](https://algoedgeinsights.beehiiv.com/p/kama-kaufman-adaptive-moving-average-strategy-python) |
| [Confidence-scored hammer candle + RSI mean reversion on Tesla (TSLA)](11-hammer-rsi-mean-reversion/) | Score every candle from 0 to 1 on how much it looks like a hammer (long lower wick, body near the top, small upper wick). | [Article](https://algoedgeinsights.beehiiv.com/p/risk-aware-hammer-rsi-mean-reversion-trading-strategy-grid-search-backtesting-and-walk-forward-optim) |
| [EMA crossover on stocks, gold and Bitcoin](12-ema-crossover-multi-asset/) | Hold an asset while its 10-day EMA is above its 100-day EMA, cash otherwise. | [Article](https://algoedgeinsights.beehiiv.com/p/backtesting-moving-averages-across-multiple-asset-classes) |
| [Multi-timeframe dual momentum across 8 ETFs](13-multi-timeframe-dual-momentum/) | Each month, score 8 asset-class ETFs on 1-, 3- and 12-month momentum (ranked against each other), keep only those above their 200-day average, and hold the top 4 equally. | [Article](https://algoedgeinsights.beehiiv.com/p/time-series-momentum-analysis-a-closer-look-with-python) |

## Notebooks

| Notebook | What it does | Run |
|---|---|---|
| [HRC + Active Risk Management](HRC%2BGestio%CC%81nActivadeRiesgos.ipynb) | Hierarchical clustering of the "Magnificent Seven" stocks, inverse-variance weights inside each cluster, then a risk layer: a max-drawdown stop plus weekly and monthly stops triggered by VaR breaches. Comments are in Spanish. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wondersome/strategies/blob/main/HRC%2BGestio%CC%81nActivadeRiesgos.ipynb) |

The HRC notebook computes the clusters and weights on the whole sample, so its backtest knows the future correlation structure. Treat it as a teaching example; for an honest test, re-estimate on a rolling window.

The notebooks also run on Kaggle: [kaggle.com/ayrat444](https://www.kaggle.com/ayrat444).

## Run any strategy

```bash
pip install yfinance pandas numpy
python 01-rsi2-bollinger-mean-reversion/strategy.py
```

## Get new ones first

New strategies, paper replications and honest backtests (including what fails) come out every week in [AlgoEdge Insights](https://algoedgeinsights.beehiiv.com/). Related: [quant-paper-checks](https://github.com/wondersome/quant-paper-checks), famous quant papers rebuilt from scratch and checked against their own tables.

## Disclaimer

Educational code only. Past results do not predict future returns. Nothing here is investment advice.
