from alpha_vantage.fundamentaldata import FundamentalData
import pandas as pd

# Replace 'YOUR_API_KEY' with your actual Alpha Vantage API key
api_key = 'YOUR_API_KEY'
fd = FundamentalData(key=api_key, output_format='pandas')

# List of tickers
tickers = ['QCOM','MCD']  # Add your tickers here

# Function to get annual revenue for 2023
def get_annual_revenue(ticker):
    try:
        # Fetch income statement data
        data, _ = fd.get_income_statement_annual(ticker)
        # Print the data to check the structure
        print(f"Data for {ticker}:")
        print(data.head())
        # Filter data for 2023
        data_2023 = data[data['fiscalDateEnding'] == '2023-12-31']
        if not data_2023.empty:
            revenue_2023 = data_2023['totalRevenue'].values[0]
            return revenue_2023
        else:
            return None
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None

# Print the annual revenue for each ticker
for ticker in tickers:
    revenue = get_annual_revenue(ticker)
    if revenue:
        print(f"{ticker}: ${float(revenue):,.2f}")
    else:
        print(f"{ticker}: Revenue data for 2023 not available")
