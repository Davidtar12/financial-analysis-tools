import yfinance as yf
import pandas as pd

# List of tickers
tickers = ['QCOM','MCD']  # Add your tickers here

# Function to get annual revenue for 2023
def get_annual_revenue(ticker):
    stock = yf.Ticker(ticker)
    # Fetch financials data
    financials = stock.financials.T
    # Get revenue for 2023
    try:
        revenue_2023 = financials.loc['2023-12-31', 'Total Revenue']
        return revenue_2023
    except KeyError:
        return None

# Print the annual revenue for each ticker
for ticker in tickers:
    revenue = get_annual_revenue(ticker)
    if revenue:
        print(f"${revenue:,.2f}")
    else:
        print(f"{ticker}: Revenue data for 2023 not available")

