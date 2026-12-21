"""Donchian channel breakout (the Turtle system) on Bitcoin.

Buy a close above the 20-day high; sell a close below the 10-day low or a 3x ATR trailing stop.
Short version of the AlgoEdge Insights article. Full walkthrough, trade list and payoff analysis:
https://algoedgeinsights.beehiiv.com/p/the-simplest-trend-following-system-ever-built-still-turned-1-into-150-on-bitcoin-here-s-the-full-ba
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


TICKER, START = "BTC-USD", "2015-01-01"
ENTRY_WINDOW, EXIT_WINDOW = 20, 10
ATR_WINDOW, ATR_MULT = 20, 3.0


if __name__ == "__main__":
    df = load(TICKER, START)
    close, high, low = df["Close"], df["High"], df["Low"]
    upper = high.rolling(ENTRY_WINDOW).max().shift(1)  # only past days
    lower = low.rolling(EXIT_WINDOW).min().shift(1)
    tr = pd.concat([high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1).max(axis=1)
    atr = tr.rolling(ATR_WINDOW).mean()

    held, in_pos, peak = [], False, 0.0
    for c, u, l, a in zip(close, upper, lower, atr):
        if in_pos:
            peak = max(peak, c)
            if c < l or c < peak - ATR_MULT * a:   # whichever exit comes first
                in_pos = False
        elif c > u:
            in_pos, peak = True, c
        held.append(in_pos)
    position = pd.Series(held, index=close.index, dtype=float).shift(1).fillna(0)

    ret = close.pct_change()
    report("Donchian breakout", position * ret, ppy=365)
    report("Buy & hold", ret, ppy=365)
    print(f"Time in market: {position.mean():.1%}")
