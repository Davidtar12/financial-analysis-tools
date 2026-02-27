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

def main(stock_input):
    stock_list = stock_input.strip().split('\n')

    today = datetime.today()
    start_date_1y = today - timedelta(days=365)
    start_date_5y = today - timedelta(days=365*5)
    start_date_10y = today - timedelta(days=365*10)

    sp500_performance_1y = get_stock_performance('SPY', start_date_1y)
    sp500_performance_5y = get_stock_performance('SPY', start_date_5y)
    sp500_performance_10y = get_stock_performance('SPY', start_date_10y)

    performances = {
        'Ticker': [],
        '1 Year Performance': [],
        '5 Year Performance': [],
        '10 Year Performance': [],
        'Rating 1 Year': [],
        'Rating 5 Year': [],
        'Rating 10 Year': [],
        '1 Year Perf Difference': [],
        '5 Year Perf Difference': [],
        '10 Year Perf Difference': []
    }

    for ticker in stock_list:
        ticker_performance_1y = get_stock_performance(ticker, start_date_1y)
        ticker_performance_5y = get_stock_performance(ticker, start_date_5y)
        ticker_performance_10y = get_stock_performance(ticker, start_date_10y)

        performances['Ticker'].append(ticker)
        # Handle possible None values in performance data
        for key, perf in [('1 Year Performance', ticker_performance_1y),
                          ('5 Year Performance', ticker_performance_5y),
                          ('10 Year Performance', ticker_performance_10y)]:
            performances[key].append(perf if perf is not None else 'N/A')

        # Compare with S&P 500 and handle None values
        for key, ticker_perf, sp500_perf in [('Rating 1 Year', ticker_performance_1y, sp500_performance_1y),
                                             ('Rating 5 Year', ticker_performance_5y, sp500_performance_5y),
                                             ('Rating 10 Year', ticker_performance_10y, sp500_performance_10y)]:
            if ticker_perf is not None and sp500_perf is not None:
                performances[key].append('Better' if ticker_perf > sp500_perf else 'Worse')
            else:
                performances[key].append('N/A')

        # Calculate performance differences and handle None values
        for key, ticker_perf, sp500_perf in [('1 Year Perf Difference', ticker_performance_1y, sp500_performance_1y),
                                             ('5 Year Perf Difference', ticker_performance_5y, sp500_performance_5y),
                                             ('10 Year Perf Difference', ticker_performance_10y, sp500_performance_10y)]:
            if ticker_perf is not None and sp500_perf is not None:
                performances[key].append(ticker_perf - sp500_perf)
            else:
                performances[key].append('N/A')

    df = pd.DataFrame(performances)

    # Export to text file
    df.to_csv(r"C:\Users\USERNAME\Downloads\Project\stock_performance_comparison-percentUNIQUEall10yearsLATES1.txt", sep='\t', index=False)
    return df

# Example usage
stock_input = """
AAPL
GOOG
"""  # Stock tickers entered here in newline-separated format
print(main(stock_input))