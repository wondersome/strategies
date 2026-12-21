"""Volatility squeeze on silver (SLV).

When Bollinger Bands sit inside Keltner Channels for at least 5 days, the market is unusually quiet.
When the squeeze ends, trade in the direction of momentum; exit when momentum flips.
Short version of the AlgoEdge Insights article. Full walkthrough and why the 5-day filter matters:
https://algoedgeinsights.beehiiv.com/p/the-calm-before-the-storm-trading-silver-s-volatility-squeezes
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


TICKER, START = "SLV", "2007-01-01"
BB_WINDOW, BB_STD = 20, 2.0
KC_WINDOW, KC_ATR_MULT = 20, 1.5
MIN_SQUEEZE_DAYS, MOM_WINDOW = 5, 20


if __name__ == "__main__":
    df = load(TICKER, START)
    close, high, low = df["Close"], df["High"], df["Low"]
    mid = close.rolling(BB_WINDOW).mean()
    sd = close.rolling(BB_WINDOW).std()
    tr = pd.concat([high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1).max(axis=1)
    kc_mid, atr = close.rolling(KC_WINDOW).mean(), tr.rolling(KC_WINDOW).mean()
    squeeze = (mid + BB_STD * sd < kc_mid + KC_ATR_MULT * atr) & (mid - BB_STD * sd > kc_mid - KC_ATR_MULT * atr)

    run = squeeze.groupby((~squeeze).cumsum()).cumsum()            # days in the current squeeze
    fired = ~squeeze & squeeze.shift(1, fill_value=False) & (run.shift(1) >= MIN_SQUEEZE_DAYS)
    mom = close - close.rolling(MOM_WINDOW).mean()

    held, pos = [], 0
    for f, m in zip(fired, mom):
        if pos == 1 and m < 0 or pos == -1 and m > 0:
            pos = 0
        if pos == 0 and f:
            pos = 1 if m > 0 else -1
        held.append(pos)
    position = pd.Series(held, index=close.index, dtype=float).shift(1).fillna(0)

    ret = close.pct_change()
    report("Squeeze long/short", position * ret)
    report("Buy & hold", ret)
    print(f"Time in market: {(position != 0).mean():.1%}")
