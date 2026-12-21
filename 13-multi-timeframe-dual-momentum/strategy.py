"""Multi-timeframe dual momentum across 8 ETFs.

Each month, score 8 asset-class ETFs on 1-, 3- and 12-month momentum (ranked against each other),
keep only those above their 200-day average, and hold the top 4 equally. Cash for any empty slot.
Short version of the AlgoEdge Insights article. Full walkthrough with walk-forward validation:
https://algoedgeinsights.beehiiv.com/p/time-series-momentum-analysis-a-closer-look-with-python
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


UNIVERSE = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "GLD", "DBC"]
START = "2007-01-01"
SHORT, MED, LONG, SKIP = 21, 63, 252, 21
WEIGHTS = (0.20, 0.35, 0.45)
MA_FILTER, TOP_N, REBALANCE = 200, 4, 21


if __name__ == "__main__":
    px = load(UNIVERSE, START)["Close"].dropna()
    mom_s = px / px.shift(SHORT) - 1
    mom_m = px.shift(SKIP) / px.shift(MED) - 1
    mom_l = px.shift(SKIP) / px.shift(LONG) - 1
    score = sum(w * m.rank(axis=1, pct=True) for w, m in zip(WEIGHTS, (mom_s, mom_m, mom_l)))
    trend_ok = px > px.rolling(MA_FILTER).mean()

    weights = pd.DataFrame(0.0, index=px.index, columns=px.columns)
    current = pd.Series(0.0, index=px.columns)
    for i, date in enumerate(px.index):
        if i >= LONG and (i - LONG) % REBALANCE == 0:
            eligible = score.loc[date][trend_ok.loc[date]].dropna()
            picks = eligible.nlargest(TOP_N).index
            current = pd.Series(0.0, index=px.columns)
            current[picks] = 1.0 / TOP_N          # unused slots stay in cash
        weights.loc[date] = current
    rets = px.pct_change()
    strat = (weights.shift(1) * rets).sum(axis=1).iloc[LONG + 1:]

    report("Dual momentum, top 4", strat)
    report("Equal weight, all 8", rets.mean(axis=1).iloc[LONG + 1:])
    report("SPY buy & hold", rets["SPY"].iloc[LONG + 1:])
