import yfinance as yf

def calculate_debt_to_equity_ratio(ticker):
    try:
        stock = yf.Ticker(ticker)
        bs = stock.balance_sheet

        total_debt = bs.loc['Total Debt'].iloc[0]
        total_equity = bs.loc['Stockholders Equity'].iloc[0]

        debt_equity_ratio = total_debt / total_equity if total_equity else None
        return debt_equity_ratio
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None

# Example usage
ticker = "MSCI"  # Replace with your desired stock ticker
de_ratio = calculate_debt_to_equity_ratio(ticker)
if de_ratio is not None:
    print(f"The Debt-to-Equity Ratio for {ticker} is: {de_ratio}")
else:
    print(f"Data not available for {ticker}")