import pandas as pd
import yfinance as yf
import datetime

def get_ipo_data(ticker, ipo_date):
    """Fetches IPO, post-IPO, and current price data.

    Args:
        ticker (str): The stock ticker symbol.
        ipo_date (datetime.date): The IPO date of the stock.

    Returns:
        pandas.DataFrame: DataFrame containing IPO, initial post-IPO, and current prices.
    """

    ipo_day_data = yf.download(ticker, start=ipo_date, end=ipo_date)

    # IPO Price (use adjusted close if available to account for splits, dividends)
    if not ipo_day_data.empty:
        ipo_price = ipo_day_data['Adj Close'][0]
    else:
        ipo_price = None

    start_post_ipo = ipo_date + datetime.timedelta(days=1)
    end_date = datetime.datetime.today()

    post_ipo_data = yf.download(ticker, start=start_post_ipo, end=end_date)

    initial_post_ipo_open = post_ipo_data['Open'].iloc[0]
    final_close = post_ipo_data['Close'].iloc[-1]

    result = pd.DataFrame({
        'Ticker': ticker,
        'IPO Price': ipo_price,
        'Initial Post-IPO Open': initial_post_ipo_open,
        'Final Close': final_close
    }, index=[0])

    return result

def main():
    # Define your tickers and associated IPO dates directly here
    tickers = ['NDAQ','LRCX','WST','ASML','ADBE','NVDA','NOW','MSCI','NU','AMD','SHOP']
    ipo_dates = [
        datetime.date(2006,5,24),
        datetime.date(1995,4,20),
        datetime.date(2017,3,22),
        datetime.date(1997,9,4),
        datetime.date(1980,12,5),
        datetime.date(1999,5,5),
        datetime.date(2019,4,16),
        datetime.date(1971,2,9),
        datetime.date(2021,12,22),
        datetime.date(1967,6,29),
        datetime.date(2015,5,5)
    ]

    all_data = []
    for ticker, ipo_date in zip(tickers, ipo_dates):
        try:
            data = get_ipo_data(ticker, ipo_date)
            all_data.append(data)
        except Exception as e:
            print(f"Error processing {ticker}: {e}")

    if all_data:
        combined_data = pd.concat(all_data, ignore_index=True)
        print(combined_data)
    else:
        print("No valid data retrieved.")

if __name__ == "__main__":
    main()