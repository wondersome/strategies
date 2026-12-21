"""Volatility-managed portfolio: hold less stock after a wild month.

Each month, scale SPY exposure by the inverse of last month's realized variance (capped at 1.5x),
so the strategy has the same average risk as buy and hold.
Short version of the AlgoEdge Insights article. Full walkthrough, crisis-by-crisis view and costs:
https://algoedgeinsights.beehiiv.com/p/the-do-less-strategy-hold-less-stock-when-markets-get-wild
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


TICKER, START = "SPY", "1994-01-01"
MAX_LEVERAGE = 1.5


if __name__ == "__main__":
    daily = load(TICKER, START)["Close"].pct_change().dropna()
    month = daily.index.to_period("M")
    var = daily.groupby(month).var()                    # realized variance of each month
    mret = (1 + daily).groupby(month).prod() - 1       # each month's return

    raw = 1 / var.shift(1)                               # decided at the end of the previous month
    c = mret.std() / (raw * mret).std()                  # match buy-and-hold volatility (uses the full sample)
    weight = (c * raw).clip(upper=MAX_LEVERAGE)

    report("Volatility-managed", (weight * mret).dropna(), ppy=12)
    report("Buy & hold", mret, ppy=12)
    print(f"Average exposure: {weight.mean():.2f}x")
    print("The scaling constant c uses the whole sample; the article explains why that matters and what changes without it.")
