import yfinance as yf
import pandas as pd


def fetch_fcf_capex_marketcap(tickers):
    results = []  # Initialize a list to store the results

    for ticker in tickers:
        stock = yf.Ticker(ticker)  # Create a Ticker object

        try:
            # Access the cash flow statement
            cash_flow_statement = stock.cashflow

            # Extract the most recent values for Free Cash Flow and Capital Expenditure
            fcf = cash_flow_statement.loc['Free Cash Flow'][
                0] if 'Free Cash Flow' in cash_flow_statement.index else None
            capex = cash_flow_statement.loc['Capital Expenditure'][
                0] if 'Capital Expenditure' in cash_flow_statement.index else None

            # Fetch the market capitalization from the stock info
            market_cap = stock.info.get('marketCap', None)


            results.append((ticker, market_cap, fcf, capex))

        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")
            results.append((ticker, None, None, None))  # In case of any error, append None values

    # Convert the results into a DataFrame for easier viewing and manipulation
    df_results = pd.DataFrame(results, columns=['Ticker', 'Market Cap', 'Free Cash Flow', 'Capital Expenditure'])

    return df_results


# Example usage
tickers = ['ABNB', 'BKNG', 'CMG', 'DLR', 'EA', 'EBAY', 'EXPE', 'HSY', 'MAR', 'MELI', 'MSFT', 'MDLZ', 'NKE', 'PARA', 'GOOGL', 'SKZ', 'SOFI', 'SONY', 'SPOT', 'UPWK', 'DIS', 'YUM', 'K', 'WEN', 'QSR', 'KHC', 'CSPX', 'IUIT', 'AMD', 'NU', 'NDAQ', 'NVDA', 'ADBE', 'FTEC', 'QQQ', 'SOXX', 'XSD', 'VUG', 'VGT', 'VOO']  # List of tickers you're interested in
df_fcf_capex_marketcap = fetch_fcf_capex_marketcap(tickers)
print(df_fcf_capex_marketcap)
