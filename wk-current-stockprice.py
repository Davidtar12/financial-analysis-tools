import yfinance as yf

def get_current_stock_price(ticker):
    stock = yf.Ticker(ticker)
    stock_info = stock.info
    return stock_info.get('currentPrice')

# List of stock tickers
tickers = ['QCOM','MCD']
# Retrieve current price for each stock
for ticker in tickers:
    current_price = get_current_stock_price(ticker)
    print(f"Current Price of {ticker}: {current_price}")