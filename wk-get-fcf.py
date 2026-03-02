import yfinance as yf

# Fetch the stock data
ticker = yf.Ticker('AAPL')

# Get cash flow statement
cash_flow_statement = ticker.cashflow

# Print the first few rows of the cash flow statement
print(cash_flow_statement.head())

# Replace these with the correct keys from the DataFrame
operating_cash_flow_key = 'Total Cash From Operating Activities'
capital_expenditures_key = 'Capital Expenditures'

# Calculate Free Cash Flow
try:
    operating_cash_flow = cash_flow_statement.loc[operating_cash_flow_key]
    capital_expenditures = cash_flow_statement.loc[capital_expenditures_key]
    free_cash_flow = operating_cash_flow - capital_expenditures
    print("Free Cash Flow:")
    print(free_cash_flow)
except KeyError as e:
    print(f"Key error: {e}. Please check the DataFrame for the correct keys.")