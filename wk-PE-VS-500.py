import yfinance as yf
import pandas as pd

# Function to get PE ratio for a given ticker
def get_pe_ratio(ticker):
    stock = yf.Ticker(ticker)
    info = stock.info
    return info.get('trailingPE', None)

# Manually include the tickers
tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']  # Add your tickers here

# Get the PE ratio for the S&P 500 (using VOO as a proxy)
sp500_pe = get_pe_ratio('VOO')

# Create a DataFrame to store the results
data = {
    'Ticker': tickers,
    'PE Ratio': [get_pe_ratio(ticker) for ticker in tickers],
    'SP500 PE Ratio': [sp500_pe] * len(tickers),
    'Comparison': ['Lower' if pe < sp500_pe else 'Higher' if pe > sp500_pe else 'Equal' for pe in [get_pe_ratio(ticker) for ticker in tickers]]
}

df = pd.DataFrame(data)

# Display the DataFrame
print(df)