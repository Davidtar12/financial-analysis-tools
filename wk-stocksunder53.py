import yfinance as yf
import pandas as pd

# List of tickers to ignore
IGNORED_TICKERS = ['MRTX']

def format_tickers(tickers):
    return [ticker.replace('.', '-') for ticker in tickers if ticker not in IGNORED_TICKERS]

def get_current_stock_price(ticker):
    stock = yf.Ticker(ticker)
    stock_info = stock.info
    return stock_info.get('currentPrice')

def get_sp500_tickers():
    url = 'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'
    tables = pd.read_html(url)
    sp500_tickers = format_tickers(tables[0]['Symbol'].tolist())
    return sp500_tickers

def get_nasdaq100_tickers():
    url = 'https://en.wikipedia.org/wiki/NASDAQ-100'
    tables = pd.read_html(url)
    nasdaq100_tickers = format_tickers(tables[4]['Ticker'].tolist())
    return nasdaq100_tickers

def get_russell1000_tickers():
    url = 'https://en.wikipedia.org/wiki/Russell_1000_Index'
    tables = pd.read_html(url)
    russell1000_tickers = format_tickers(tables[2]['Ticker'].tolist())
    return russell1000_tickers

def stocks_under_price(tickers, price_threshold):
    stocks = {}
    for ticker in tickers:
        current_price = get_current_stock_price(ticker)
        if current_price and current_price < price_threshold:
            stocks[ticker] = current_price
    return stocks

def print_stocks_under_price(tickers, price_threshold, index_name):
    stocks = stocks_under_price(tickers, price_threshold)
    if stocks:
        print(f"Stocks under ${price_threshold} in {index_name}:")
        for ticker, price in stocks.items():
            print(f"  {ticker}: ${price:.2f}")
    else:
        print(f"No stocks under ${price_threshold} found in {index_name}.")

def main():
    sp500_tickers = get_sp500_tickers()
    nasdaq100_tickers = get_nasdaq100_tickers()
    russell1000_tickers = get_russell1000_tickers()

    print_stocks_under_price(sp500_tickers, 61, "S&P 500")
    print_stocks_under_price(nasdaq100_tickers, 61, "Nasdaq 100")
    print_stocks_under_price(russell1000_tickers, 61, "Russell 1000")

if __name__ == "__main__":
    main()