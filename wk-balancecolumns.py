import yfinance as yf

# Fetch the stock data
ticker = yf.Ticker('AAPL')  # Replace 'AAPL' with your desired ticker

# Get balance sheet data
balance_sheet = ticker.balance_sheet

# Print column names to find the correct key for Total Liabilities
print("Column Names in Balance Sheet:")
print(balance_sheet.transpose().columns)