"""Confidence-scored hammer candle + RSI mean reversion on Tesla (TSLA).

Score every candle from 0 to 1 on how much it looks like a hammer (long lower wick,
body near the top, small upper wick). Buy a strong hammer when RSI says oversold;
exit on an RSI bounce, a profit target or after a set number of days.
Short version of the AlgoEdge Insights article. Full walkthrough with the 2,160-combination grid search and walk-forward test:
https://algoedgeinsights.beehiiv.com/p/risk-aware-hammer-rsi-mean-reversion-trading-strategy-grid-search-backtesting-and-walk-forward-optim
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


TICKER, START = "TSLA", "2020-01-01"
RSI_PERIOD, RSI_BUY, RSI_SELL = 14, 40, 60
HAMMER_THRESHOLD, TAKE_PROFIT, MAX_HOLD_DAYS = 0.75, 0.10, 10


def rsi(close, n):
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, min_periods=n).mean()
    down = (-d.clip(upper=0)).ewm(alpha=1 / n, min_periods=n).mean()
    return 100 - 100 / (1 + up / down)


def hammer_score(df):
    o, h, l, c = df["Open"], df["High"], df["Low"], df["Close"]
    body = (c - o).abs().replace(0, np.nan)
    rng = (h - l).replace(0, np.nan)
    lower = (np.minimum(o, c) - l) / body
    upper = (h - np.maximum(o, c)) / body
    position = (np.minimum(o, c) - l) / rng
    score = (0.5 * (lower / 3).clip(upper=1)
             + 0.3 * (position / 0.7).clip(upper=1)
             + 0.2 * (1 - upper).clip(lower=0))
    return score.fillna(0)


if __name__ == "__main__":
    df = load(TICKER, START)
    close = df["Close"]
    r = rsi(close, RSI_PERIOD)
    entry = (hammer_score(df) > HAMMER_THRESHOLD) & (r < RSI_BUY)

    held, in_pos, entry_px, days = [], False, 0.0, 0
    for c, e, ri in zip(close, entry, r):
        if in_pos:
            days += 1
            if ri > RSI_SELL or c / entry_px - 1 >= TAKE_PROFIT or days >= MAX_HOLD_DAYS:
                in_pos = False
        elif e:
            in_pos, entry_px, days = True, c, 0   # signal at today's close, held from tomorrow
        held.append(in_pos)
    position = pd.Series(held, index=close.index, dtype=float).shift(1).fillna(0)

    ret = close.pct_change()
    report("Hammer + RSI", position * ret)
    report("Buy & hold", ret)
    print(f"Time in market: {position.mean():.1%}")
    print("Parameters here are fixed by hand. The article picks them by grid search and checks them walk-forward.")
