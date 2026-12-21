"""The overnight effect.

Split every SPY day into the overnight return (yesterday's close to today's open)
and the intraday return (open to close), and compare the two.
Short version of the AlgoEdge Insights article. Full walkthrough, era-by-era tests and the filtered strategy:
https://algoedgeinsights.beehiiv.com/p/spy-overnight-vs-intraday-returns-since-2000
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


TICKER, START = "SPY", "2000-01-01"


if __name__ == "__main__":
    df = load(TICKER, START)
    overnight = df["Open"] / df["Close"].shift(1) - 1
    intraday = df["Close"] / df["Open"] - 1
    total = df["Close"].pct_change()
    # (1 + overnight) * (1 + intraday) = 1 + total, exactly

    for name, r in [("Overnight only", overnight), ("Intraday only", intraday), ("Buy & hold", total)]:
        report(name, r)
        print(f"{'':<26} $1 grew to ${(1 + r.dropna()).prod():.2f}")
    print("Trading costs are ignored. Two trades a day eat most of the overnight edge; the article shows how much.")
