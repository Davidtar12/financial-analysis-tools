import yfinance as yf
from datetime import datetime, timedelta


def calculate_returns(tickers):
    end_date = datetime.now()
    start_date_5yr = end_date - timedelta(days=5 * 365)
    start_date_10yr = end_date - timedelta(days=10 * 365)

    results = []

    for ticker in tickers:
        data_5yr = yf.download(ticker, start=start_date_5yr, end=end_date)
        data_10yr = yf.download(ticker, start=start_date_10yr, end=end_date)

        if not data_5yr.empty and not data_10yr.empty:
            price_initial_5yr = data_5yr.iloc[0]['Open']
            price_final_5yr = data_5yr.iloc[-1]['Close']
            total_return_5yr = ((price_final_5yr - price_initial_5yr) / price_initial_5yr) * 100

            price_initial_10yr = data_10yr.iloc[0]['Open']
            price_final_10yr = data_10yr.iloc[-1]['Close']
            total_return_10yr = ((price_final_10yr - price_initial_10yr) / price_initial_10yr) * 100

            results.append({
                'Ticker': ticker,
                '5 Year Total Return (%)': total_return_5yr,
                '10 Year Total Return (%)': total_return_10yr,
            })
        else:
            results.append({
                'Ticker': ticker,
                'Error': 'Not enough data available'
            })

    return results


# Example usage:
tickers = ['AAPL', 'MSFT', 'GOOG', 'VOO', 'SPOT', 'DIS', 'QQQM', 'JEPI', 'VUAL', 'VXUS', 'SCHB', 'SCHC', 'VTI','VUSA', 'VUAA', 'QQQ']  # Add your tickers here
returns = calculate_returns(tickers)
for result in returns:
    print(result)
