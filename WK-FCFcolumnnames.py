import yfinance as yf

# Fetch the stock data
ticker = yf.Ticker('AAPL')  # Replace 'AAPL' with your desired ticker

# Get cash flow statement
cash_flow_statement = ticker.cashflow

# Print column names to find the correct keys
print("Column Names in Cash Flow Statement:")
print(cash_flow_statement.transpose().columns)