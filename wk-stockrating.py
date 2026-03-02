import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

def get_stock_performance(ticker, start_date):
    stock = yf.Ticker(ticker)
    today = datetime.today()
    df = stock.history(start=start_date, end=today)
    return df['Close'].iloc[-1] / df['Close'].iloc[0] - 1  # Calculate performance

def compare_with_sp500(ticker_performance, sp500_performance):
    return 'Better' if ticker_performance > sp500_performance else 'Worse'

def main(stock_input):
    stock_list = stock_input.strip().split('\n')

    today = datetime.today()
    start_date_1y = today - timedelta(days=365)
    start_date_5y = today - timedelta(days=365*5)

    sp500_performance_1y = get_stock_performance('SPY', start_date_1y)
    sp500_performance_5y = get_stock_performance('SPY', start_date_5y)

    performances = {
        'Ticker': [],
        '1 Year Performance': [],
        '5 Year Performance': [],
        'Rating 1 Year': [],
        'Rating 5 Year': []
    }

    for ticker in stock_list:
        ticker_performance_1y = get_stock_performance(ticker, start_date_1y)
        ticker_performance_5y = get_stock_performance(ticker, start_date_5y)

        performances['Ticker'].append(ticker)
        performances['1 Year Performance'].append(ticker_performance_1y)
        performances['5 Year Performance'].append(ticker_performance_5y)
        performances['Rating 1 Year'].append(compare_with_sp500(ticker_performance_1y, sp500_performance_1y))
        performances['Rating 5 Year'].append(compare_with_sp500(ticker_performance_5y, sp500_performance_5y))

    df = pd.DataFrame(performances)

    # Export to text file
    df.to_csv(r"C:\Users\USERNAME\Downloads\Project\Stocksstock_performance_comparison.txt", sep='\t', index=False)
    return df

# Example usage
stock_input = """
MSFT
AAPL
AMZN
NVDA
GOOGL
META
GOOG
BRK-B
TSLA
LLY
JPM
"""  # Stock tickers entered here in newline-separated format
print(main(stock_input))