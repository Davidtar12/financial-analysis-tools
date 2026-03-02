import yfinance as yf
import pandas as pd

def fetch_market_cap(tickers):
    results = []  # Initialize a list to store the results

    for ticker in tickers:
        stock = yf.Ticker(ticker)  # Create a Ticker object

        try:
            # Fetch the market capitalization from the stock info
            market_cap = stock.info.get('marketCap', None)

            results.append((ticker, market_cap))

        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")
            results.append((ticker, None))  # In case of any error, append None value

    # Convert the results into a DataFrame for easier viewing and manipulation
    df_results = pd.DataFrame(results, columns=['Ticker', 'Market Cap'])

    # Adjust the display options to show full numbers without scientific notation
    pd.set_option('display.float_format', '{:,.2f}'.format)

    return df_results

# Example usage
tickers = ['QCOM','MCD']  # List of tickers you're interested in
df_market_cap = fetch_market_cap(tickers)

# Print the DataFrame to console in a copy-paste friendly format
print(df_market_cap.to_string(index=False))