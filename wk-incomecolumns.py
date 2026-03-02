import yfinance as yf

# Fetch the stock data
ticker = yf.Ticker('AAPL')  # Replace 'AAPL' with your desired ticker

# Get income statement
income_statement = ticker.financials

# Print column names to find the correct keys
print("Column Names in Income Statement:")
print(income_statement.transpose().columns)