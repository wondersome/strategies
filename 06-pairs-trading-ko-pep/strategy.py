"""Pairs trading: Coca-Cola vs PepsiCo.

Trade the spread between two stocks that move together: when it stretches 2 standard
deviations from normal, bet on it coming back; exit near the mean.
Short version of the AlgoEdge Insights article. Full walkthrough with cointegration tests and a Kalman-filter hedge ratio:
https://algoedgeinsights.beehiiv.com/p/a-robust-pairs-trading-strategy-with-ko-and-pep-in-python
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


A, B, START = "KO", "PEP", "2018-01-01"
BETA_WINDOW = 252     # hedge ratio from the past year only (no look-ahead)
Z_WINDOW = 60
Z_ENTRY, Z_EXIT = 2.0, 0.5


if __name__ == "__main__":
    px = load([A, B], START)["Close"].dropna()
    la, lb = np.log(px[A]), np.log(px[B])
    beta = la.rolling(BETA_WINDOW).cov(lb) / lb.rolling(BETA_WINDOW).var()
    spread = la - beta * lb
    z = (spread - spread.rolling(Z_WINDOW).mean()) / spread.rolling(Z_WINDOW).std()

    held, pos = [], 0
    for zi in z:
        if pos == 0 and zi > Z_ENTRY:
            pos = -1      # spread too wide: short A, long B
        elif pos == 0 and zi < -Z_ENTRY:
            pos = 1       # spread too narrow: long A, short B
        elif pos != 0 and abs(zi) < Z_EXIT:
            pos = 0
        held.append(pos)
    position = pd.Series(held, index=z.index, dtype=float).shift(1).fillna(0)

    ra, rb = px[A].pct_change(), px[B].pct_change()
    pair_ret = position * (ra - beta.shift(1) * rb) / (1 + beta.shift(1).abs())
    report(f"Pair {A}/{B}", pair_ret.fillna(0))
    print(f"Days in a trade: {(position != 0).mean():.1%}")
