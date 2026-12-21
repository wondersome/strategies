"""50-day WMA trend filter + ATR volatility filter.

Hold the market only when price is above a rising 50-day weighted moving average
and volatility is not unusually high.
Short version of the AlgoEdge Insights article. Full walkthrough and charts:
https://algoedgeinsights.beehiiv.com/p/why-the-50-day-wma-dominates-a-quantitative-risk-return-analysis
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


TICKER, START = "SPY", "2015-01-01"
WMA_WINDOW, SLOPE_LOOKBACK = 50, 5
ATR_WINDOW, VOL_LOOKBACK, VOL_MULTIPLIER = 14, 252, 1.5


if __name__ == "__main__":
    df = load(TICKER, START)
    close = df["Close"]
    w = np.arange(1, WMA_WINDOW + 1)
    wma = close.rolling(WMA_WINDOW).apply(lambda x: x @ w / w.sum(), raw=True)

    tr = pd.concat([df["High"] - df["Low"],
                    (df["High"] - close.shift()).abs(),
                    (df["Low"] - close.shift()).abs()], axis=1).max(axis=1)
    atr_pct = tr.rolling(ATR_WINDOW).mean() / close
    calm = atr_pct < atr_pct.rolling(VOL_LOOKBACK).median() * VOL_MULTIPLIER

    signal = (close > wma) & (wma.diff(SLOPE_LOOKBACK) > 0) & calm
    position = signal.astype(float).shift(1).fillna(0)  # act on the next bar

    ret = close.pct_change()
    report("WMA50 + ATR filter", position * ret)
    report("Buy & hold", ret)
    print(f"Time in market: {position.mean():.1%}")
