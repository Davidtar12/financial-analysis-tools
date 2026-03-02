import yfinance as yf
from datetime import datetime


def get_inception_date(ticker):
    """Get the inception date of the stock."""
    stock = yf.Ticker(ticker)
    history = stock.history(period="max")
    inception_date = history.index[0].date()
    return inception_date


def calculate_performance(ticker, start_date):
    """Calculate the performance of the stock and VFINX since the inception date."""
    stock = yf.Ticker(ticker)
    vfinx = yf.Ticker("VFINX")

    stock_history = stock.history(start=start_date)
    vfinx_history = vfinx.history(start=start_date)

    if stock_history.empty or vfinx_history.empty:
        raise ValueError("Not enough data available for the specified period.")

    stock_start_price = stock_history['Close'].iloc[0]
    stock_end_price = stock_history['Close'].iloc[-1]
    stock_perf = (stock_end_price - stock_start_price) / stock_start_price * 100

    vfinx_start_price = vfinx_history['Close'].iloc[0]
    vfinx_end_price = vfinx_history['Close'].iloc[-1]
    vfinx_perf = (vfinx_end_price - vfinx_start_price) / vfinx_start_price * 100

    return stock_perf, vfinx_perf


def compare_performance(ticker):
    """Compare the performance of the stock versus VFINX since inception."""
    inception_date = get_inception_date(ticker)
    stock_perf, vfinx_perf = calculate_performance(ticker, inception_date)

    if stock_perf > vfinx_perf:
        classification = "Better"
    else:
        classification = "Worse"

    return {
        "Ticker": ticker,
        "Inception Date": inception_date,
        "Ticker Performance (%)": stock_perf,
        "SP500 Performance (%)": vfinx_perf,
        "Classification": classification
    }


if __name__ == "__main__":
    # List of tickers to analyze
    tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "NU", "INTC"]  # Add your tickers here

    for ticker in tickers:
        result = compare_performance(ticker)

        print(f"Ticker: {result['Ticker']}")
        print(f"Inception Date: {result['Inception Date']}")
        print(f"Ticker Performance (%): {result['Ticker Performance (%)']:.2f}%")
        print(f"SP500 Performance (%): {result['SP500 Performance (%)']:.2f}%")
        print(f"Classification: {result['Classification']}")
        print("-" * 40)