import yfinance as yf
import pandas as pd

# List of tickers
tickers = [
    "MMM", "AOS", "ABT", "ABBV", "ACN", "ADBE", "AMD", "AES", "AFL", "A", "APD", "ABNB", "AKAM", "ALB", "ARE",
    "ALGN", "ALLE", "LNT", "ALL", "GOOGL", "GOOG", "MO", "AMZN", "AMCR", "AEE", "AAL", "AEP", "AXP", "AIG", "AMT",
    "AWK", "AMP", "AME", "AMGN"
]

# Create a list to hold the results
results_list = []

# Loop through each ticker and get the sector information
for ticker in tickers:
    try:
        stock = yf.Ticker(ticker)
        sector = stock.info.get('sector', 'N/A')  # Use 'N/A' if sector info is not available
        results_list.append({'Ticker': ticker, 'Sector': sector})
    except Exception as e:
        results_list.append({'Ticker': ticker, 'Sector': 'Error'})
        print(f"Error retrieving data for {ticker}: {e}")

# Convert the list to a DataFrame
results = pd.DataFrame(results_list)

# Print the DataFrame
print(results)