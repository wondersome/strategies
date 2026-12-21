"""Turn-of-the-month effect.

Hold SPY only on the last 3 and the first 3 trading days of each month, cash otherwise.
Short version of the AlgoEdge Insights article. Full walkthrough, event study and walk-forward test:
https://algoedgeinsights.beehiiv.com/p/the-turn-of-the-month-effect-is-real-i-tested-it-on-26-years-of-spy-to-prove-it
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
DAYS_END, DAYS_START = 3, 3


if __name__ == "__main__":
    close = load(TICKER, START)["Close"]
    ret = close.pct_change()

    month = close.index.to_period("M")
    day_in_month = close.groupby(month).cumcount() + 1               # 1 = first trading day
    days_left = close.groupby(month).transform("size") - day_in_month  # 0 = last trading day
    in_window = (days_left <= DAYS_END - 1) | (day_in_month <= DAYS_START)
    # The calendar is known in advance, so holding on these days uses no future information.
    # (For the current month the last days are only known once the month is over; in live
    #  trading use the exchange calendar.)

    report("Turn of month", ret.where(in_window, 0.0))
    report("Buy & hold", ret)
    print(f"Time in market: {in_window.mean():.1%}")
