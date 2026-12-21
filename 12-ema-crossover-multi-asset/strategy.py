"""EMA crossover on stocks, gold and Bitcoin.

Hold an asset while its 10-day EMA is above its 100-day EMA, cash otherwise.
Run on SPY, GLD and BTC-USD to see how one trend rule behaves on three very different markets.
Short version of the AlgoEdge Insights article. Full walkthrough with the parameter grid search and rolling Sharpe:
https://algoedgeinsights.beehiiv.com/p/backtesting-moving-averages-across-multiple-asset-classes
"""

import numpy as np
import pandas as pd
import yfinance as yf


def load(tickers, start, end=None):
    """Daily prices adjusted for splits and dividends."""
    df = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
    if isinstance(tickers, str) and isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df.dropna(how="all")


def report(name, rets, ppy=252):
    """CAGR, Sharpe and max drawdown of a daily return series."""
    rets = rets.dropna()
    eq = (1 + rets).cumprod()
    cagr = eq.iloc[-1] ** (ppy / len(rets)) - 1
    sharpe = np.sqrt(ppy) * rets.mean() / rets.std()
    mdd = (eq / eq.cummax() - 1).min()
    print(f"{name:<26} CAGR {cagr:7.2%}   Sharpe {sharpe:5.2f}   Max drawdown {mdd:7.2%}")


TICKERS, START = ["SPY", "GLD", "BTC-USD"], "2016-04-24"
FAST_SPAN, SLOW_SPAN = 10, 100


if __name__ == "__main__":
    close = load(TICKERS, START)["Close"]
    for t in TICKERS:
        c = close[t].dropna()
        fast = c.ewm(span=FAST_SPAN, adjust=False).mean()
        slow = c.ewm(span=SLOW_SPAN, adjust=False).mean()
        position = (fast > slow).astype(float).shift(1).fillna(0)
        ret = c.pct_change()
        ppy = 365 if t.endswith("-USD") else 252   # crypto trades every day
        report(f"{t} EMA {FAST_SPAN}/{SLOW_SPAN}", position * ret, ppy)
        report(f"{t} buy & hold", ret, ppy)
