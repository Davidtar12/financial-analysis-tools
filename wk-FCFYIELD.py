import yfinance as yf

# Fetch the stock data for NASDAQ (NDAQ)
ticker = yf.Ticker('NDAQ')

# Get market capitalization
market_cap = ticker.info['marketCap']

# Calculate average FCF from provided values
average_fcf = (1554000000 + 920000000 + 1064000000) / 3

# Calculate FCF Yield
fcf_yield = (average_fcf / market_cap) * 100

print(f"NDAQ FCF Yield: {fcf_yield:.2f}%")