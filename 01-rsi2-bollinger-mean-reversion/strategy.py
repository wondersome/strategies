"""RSI(2) + Bollinger Band mean reversion.

Buy a sharp dip inside an uptrend, sell on the bounce.
Short version of the AlgoEdge Insights article. Full walkthrough, charts and trade-by-trade analysis:
https://algoedgeinsights.beehiiv.com/p/i-backtested-the-classic-rsi-2-mean-reversion-strategy-on-26-years-of-spy-181-trades-82-win-rate-her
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
BB_WINDOW, BB_STD = 20, 2.0
RSI_WINDOW, RSI_OVERSOLD, RSI_EXIT = 2, 10, 60
TREND_SMA = 200


def rsi(close, n):
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, min_periods=n).mean()
    down = (-d.clip(upper=0)).ewm(alpha=1 / n, min_periods=n).mean()
    return 100 - 100 / (1 + up / down)


if __name__ == "__main__":
    df = load(TICKER, START)
    close = df["Close"]
    mid = close.rolling(BB_WINDOW).mean()
    lower = mid - BB_STD * close.rolling(BB_WINDOW).std()
    r = rsi(close, RSI_WINDOW)
    uptrend = close > close.rolling(TREND_SMA).mean()

    entry = (close < lower) & (r < RSI_OVERSOLD) & uptrend
    exit_ = (r > RSI_EXIT) | (close > mid)

    # one trade at a time: hold from the day after the entry signal until the exit signal
    held, in_pos = [], False
    for e, x in zip(entry, exit_):
        if in_pos and x:
            in_pos = False
        elif not in_pos and e:
            in_pos = True
        held.append(in_pos)
    position = pd.Series(held, index=close.index, dtype=float).shift(1).fillna(0)

    ret = close.pct_change()
    report("RSI(2) + Bollinger", position * ret)
    report("Buy & hold", ret)
    print(f"Time in market: {position.mean():.1%}")
