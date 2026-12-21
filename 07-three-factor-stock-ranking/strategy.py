"""Three stock-ranking factors on 29 large caps.

Every month, rank 29 well-known stocks by momentum, low volatility or short-term reversal,
and hold the top 6 equally weighted. Benchmark: all 29 equally weighted.
Short version of the AlgoEdge Insights article. Full walkthrough and why the combined score lost:
https://algoedgeinsights.beehiiv.com/p/i-built-a-3-factor-stock-ranking-model-on-29-mega-caps-the-best-single-factor-beat-my-smarter-combin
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


UNIVERSE = ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "INTC", "AMD",
            "JPM", "BAC", "GS", "MS", "BRK-B",
            "JNJ", "UNH", "PFE", "ABBV", "MRK",
            "XOM", "CVX", "COP",
            "KO", "PEP", "WMT", "COST", "PG",
            "AMZN", "TSLA", "V", "MA"]
START, TOP_N = "2010-01-01", 6


def monthly_returns(ranking, monthly_ret):
    """Hold the TOP_N best-ranked stocks over the next month."""
    out = []
    for date in ranking.index[:-1]:
        scores = ranking.loc[date].dropna()
        if len(scores) < TOP_N:
            continue
        picks = scores.nlargest(TOP_N).index
        nxt = monthly_ret.index[monthly_ret.index.get_loc(date) + 1]
        out.append((nxt, monthly_ret.loc[nxt, picks].mean()))
    return pd.Series(dict(out))


if __name__ == "__main__":
    daily = load(UNIVERSE, START)["Close"]
    monthly = daily.resample("ME").last()
    mret = monthly.pct_change()

    factors = {
        "Momentum (12-1)": monthly.shift(1) / monthly.shift(12) - 1,
        "Low volatility": -(daily.pct_change().rolling(252).std().resample("ME").last()),
        "Short-term reversal": -mret,
    }
    for name, score in factors.items():
        report(name, monthly_returns(score, mret), ppy=12)
    report("Equal weight, all 29", mret.mean(axis=1).iloc[13:], ppy=12)
    print("Note: today's 29 well-known names were picked with hindsight, which flatters every line above.")
