"""Stock Price Tracker — interactive Streamlit app.

Same analysis as stock_tracker.ipynb (returns, volatility, correlation,
summary report), but with company and year picked at runtime instead of
hardcoded.
"""

import datetime

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import yfinance as yf

st.set_page_config(page_title="Stock Price Tracker", layout="wide")
st.title("📈 Stock Price Tracker")

with st.sidebar:
    st.header("Portfolio settings")
    tickers_input = st.text_input("Tickers (comma-separated)", "AAPL, MSFT, JPM")
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]

    current_year = datetime.date.today().year
    year = st.selectbox("Year", list(range(current_year, 1999, -1)), index=0)
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"

    run = st.button("Run analysis", type="primary")

if not run:
    st.info("Pick tickers and a year in the sidebar, then click **Run analysis**.")
    st.stop()

if not tickers:
    st.error("Enter at least one ticker.")
    st.stop()

with st.spinner(f"Downloading {', '.join(tickers)} for {year}..."):
    data = yf.download(tickers, start=start_date, end=end_date)

if data.empty:
    st.error("No data returned. Check the tickers and year (data may not exist yet for the current year).")
    st.stop()

close = data["Close"] if len(tickers) > 1 else data[["Close"]].rename(columns={"Close": tickers[0]})
close = close.dropna(how="all")
returns = close.pct_change().dropna()

st.subheader(f"Close Prices — {year}")
fig, ax = plt.subplots(figsize=(14, 5))
close.plot(ax=ax, title=f"Stock Close Prices {year}")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD)")
st.pyplot(fig)

st.subheader("Normalized Performance (Base = 100)")
normalized = (close / close.iloc[0]) * 100
fig, ax = plt.subplots(figsize=(14, 5))
normalized.plot(ax=ax, title=f"Normalized Stock Performance {year} (Base = 100)")
ax.set_xlabel("Date")
ax.set_ylabel("Growth (Base 100)")
st.pyplot(fig)

st.subheader("Daily Returns")
fig, ax = plt.subplots(figsize=(14, 5))
returns.plot(ax=ax, title=f"Daily Returns {year}")
ax.axhline(y=0, color="black", linewidth=1)
ax.set_xlabel("Date")
ax.set_ylabel("Daily Return")
st.pyplot(fig)

st.subheader("30-Day Rolling Volatility")
volatility = returns.rolling(window=30).std()
fig, ax = plt.subplots(figsize=(14, 5))
volatility.plot(ax=ax, title=f"30-Day Rolling Volatility {year}")
ax.set_xlabel("Date")
ax.set_ylabel("Volatility")
st.pyplot(fig)

if len(tickers) > 1:
    st.subheader("Return Correlation Matrix")
    st.dataframe(returns.corr().round(2))

st.subheader("Portfolio Summary")
summary = pd.DataFrame(
    {
        "Total Return (%)": (close.iloc[-1] / close.iloc[0] - 1) * 100,
        "Avg Daily Return (%)": returns.mean() * 100,
        "Volatility (%)": returns.std() * 100,
        "Best Day (%)": returns.max() * 100,
        "Worst Day (%)": returns.min() * 100,
    }
)
st.dataframe(summary.round(2))
