import yfinance as yf
from datetime import datetime

def get_ipo_dates(tickers):
    ipo_dates = {}  # Dictionary to store ticker and corresponding IPO date

    for ticker in tickers:
        stock = yf.Ticker(ticker)

        # Fetch historical data
        hist = stock.history(period="max")

        if hist.empty:
            ipo_dates[ticker] = f"No historical data available for {ticker}"
        else:
            # Get the earliest date from the historical data
            ipo_date = hist.index[0].date()
            ipo_dates[ticker] = ipo_date

    return ipo_dates


# Example usage
tickers = ['ABNB', 'BKNG', 'EA', 'EBAY', 'HSY', 'MAR', 'MELI', 'MSFT', 'MDLZ', 'NKE', 'GOOGL', 'SKZ', 'SONY', 'SPOT', 'DIS', 'YUM', 'K', 'QSR', 'KHC', 'AMD', 'NU', 'NDAQ', 'NVDA', 'ADBE', 'AXP', 'MA', 'V', 'PYPL']   # Replace with the stock tickers you're interested in
ipo_dates = get_ipo_dates(tickers)

for ticker, ipo_date in ipo_dates.items():
    print(f"Approximate IPO date for {ticker}: {ipo_date}")