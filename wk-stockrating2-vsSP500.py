import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

def get_stock_performance(ticker, start_date):
    stock = yf.Ticker(ticker)
    today = datetime.today()
    df = stock.history(start=start_date, end=today)
    if df.empty:
        return None
    return df['Close'].iloc[-1] / df['Close'].iloc[0] - 1  # Calculate performance

def performance_difference(stock_performance, sp500_performance):
    if stock_performance is None or sp500_performance is None:
        return None
    return stock_performance - sp500_performance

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
        'Rating 5 Year': [],
        '1 Year Perf Difference': [],
        '5 Year Perf Difference': []
    }

    for ticker in stock_list:
        ticker_performance_1y = get_stock_performance(ticker, start_date_1y)
        ticker_performance_5y = get_stock_performance(ticker, start_date_5y)

        performances['Ticker'].append(ticker)
        performances['1 Year Performance'].append(ticker_performance_1y)
        performances['5 Year Performance'].append(ticker_performance_5y)
        performances['Rating 1 Year'].append('Better' if ticker_performance_1y > sp500_performance_1y else 'Worse')
        performances['Rating 5 Year'].append('Better' if ticker_performance_5y > sp500_performance_5y else 'Worse')
        performances['1 Year Perf Difference'].append(performance_difference(ticker_performance_1y, sp500_performance_1y))
        performances['5 Year Perf Difference'].append(performance_difference(ticker_performance_5y, sp500_performance_5y))

    df = pd.DataFrame(performances)

    # Export to text file
    df.to_csv(r"C:\Users\USERNAME\Downloads\Project\stock_performance_comparison-percentUNIQUEall.txt", sep='\t', index=False)
    return df

# Example usage
stock_input = """
ENPH
NVDA
BLDR
TSLA
AMD
KLAC
MRNA
PWR
CDNS
LLY
FICO
SNPS
LRCX
JBL
AAPL
AVGO
"""  # Stock tickers entered here in newline-separated format
print(main(stock_input))