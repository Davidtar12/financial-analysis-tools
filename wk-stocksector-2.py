import yfinance as yf
# List of tickers
tickers = ["AAPL", "MSFT", "GOOGL", "TSLA", "JPM"]

for ticker in tickers:
    # Get the Ticker object
    stock = yf.Ticker(ticker)

    # Get stock info
    stock_info = stock.info

    # Get sector and industry
    sector = stock_info.get('sector')
    industry = stock_info.get('industry')

    # Print the results
    print(f"Ticker: {ticker}")
    print(f"Sector: {sector}")
    print(f"Industry: {industry}")
    print("-" * 40)  # Separator for better readability