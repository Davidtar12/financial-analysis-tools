import yfinance as yf

# Define the ticker symbol
ticker_symbol = 'NVDA'  # Replace with your desired stock

# Fetch the stock data
stock = yf.Ticker(ticker_symbol)

# Get the P/E ratio
pe_ratio = stock.info.get('trailingPE')

# Check if P/E ratio is available
if pe_ratio is None:
    pe_message = "P/E Ratio data not available"
else:
    pe_message = f"P/E Ratio: {pe_ratio}"

print(f"Ticker: {ticker_symbol}")
print(pe_message)