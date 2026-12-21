"""KAMA: Kaufman's Adaptive Moving Average on Oracle (ORCL).

KAMA moves fast when price trends cleanly and almost stops when price is noisy.
Hold the stock while the close is above KAMA, cash otherwise.
Short version of the AlgoEdge Insights article. Full walkthrough with five modified KAMA versions and parameter tuning:
https://algoedgeinsights.beehiiv.com/p/kama-kaufman-adaptive-moving-average-strategy-python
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


TICKER, START = "ORCL", "2020-01-01"
ER_PERIOD, FAST, SLOW = 10, 2, 30


def kama(price, er_period, fast, slow):
    change = price.diff(er_period).abs()
    noise = price.diff().abs().rolling(er_period).sum()
    er = change / noise                                   # efficiency ratio: 1 = clean trend, 0 = noise
    fast_sc, slow_sc = 2 / (fast + 1), 2 / (slow + 1)
    sc = (er * (fast_sc - slow_sc) + slow_sc) ** 2
    out = np.full(len(price), np.nan)
    out[er_period] = price.iloc[er_period]
    for i in range(er_period + 1, len(price)):
        out[i] = out[i - 1] + sc.iloc[i] * (price.iloc[i] - out[i - 1])
    return pd.Series(out, index=price.index)


if __name__ == "__main__":
    close = load(TICKER, START)["Close"]
    k = kama(close, ER_PERIOD, FAST, SLOW)
    position = (close > k).astype(float).shift(1).fillna(0)

    ret = close.pct_change()
    report("Close above KAMA", position * ret)
    report("Buy & hold", ret)
    print(f"Time in market: {position.mean():.1%}")
