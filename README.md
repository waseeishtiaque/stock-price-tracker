# Stock Price Tracker

A portfolio analysis project (DBI Portfolio — Project 2) that downloads historical stock data and analyzes returns, volatility, and correlation for a small portfolio.

**Tickers analyzed:** AAPL, MSFT, JPM
**Period:** 2024-01-01 to 2024-12-31

## What it does

- Downloads historical price data from Yahoo Finance via `yfinance`
- Cleans data and computes daily returns
- Visualizes close prices, normalized performance (base = 100), daily returns, and 30-day rolling volatility
- Computes a return/risk correlation matrix
- Produces a summary report (total return, average daily return, volatility, best/worst day) per ticker

## Key findings

| # | Finding |
|---|---------|
| 1 | JPM had the best total return of 42.40% in 2024 |
| 2 | MSFT was the most stable stock with the lowest volatility |
| 3 | AAPL offered the best balance of risk and reward |
| 4 | JPM and AAPL have very low correlation — good for diversification |

## Tools

- Python 3.10
- pandas
- yfinance
- matplotlib
- Jupyter Notebook

## Running it

```bash
pip install -r requirements.txt
jupyter notebook stock_tracker.ipynb
```
