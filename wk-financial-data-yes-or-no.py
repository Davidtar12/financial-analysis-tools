import yfinance as yf
import pandas as pd

def check_data_availability(ticker):
    stock = yf.Ticker(ticker)
    data_availability = {
        'Ticker': ticker,
        'Balance Sheet Available': not stock.balance_sheet.empty,
        'Financials Available': not stock.financials.empty,
        'Annual Cash Flow Available': not stock.cashflow.empty,
        'Quarterly Cash Flow Available': not stock.quarterly_cashflow.empty,
        'Market Cap Available': 'marketCap' in stock.info
    }
    return data_availability

# List of tickers to check
tickers = ["NDAQ", "ASML", "MSCI", "WST", "NOW", "LRCX", "SHOP"]

# Check data availability for each ticker
data_availability_results = [check_data_availability(ticker) for ticker in tickers]

# Create DataFrame
df_data_availability = pd.DataFrame(data_availability_results)

# Export to a text file
output_file = "data_availability_summary.txt"
df_data_availability.to_csv(output_file, sep='\t', index=False)

print(f"Data availability summary has been saved to {output_file}")