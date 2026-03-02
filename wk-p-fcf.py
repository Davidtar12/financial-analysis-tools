import yfinance as yf
import pandas as pd

def calculate_p_fcf(ticker):
    stock = yf.Ticker(ticker)
    market_price = stock.info['currentPrice']

    cf = stock.cashflow
    operating_cash_flow = cf.loc['Operating Cash Flow'].iloc[0]
    capital_expenditure = cf.loc['Capital Expenditure'].iloc[0]
    free_cash_flow = operating_cash_flow - capital_expenditure

    p_fcf = market_price / (free_cash_flow / stock.info['sharesOutstanding'])
    return p_fcf

def export_p_fcf_data(tickers):
    results = []
    for ticker in tickers:
        try:
            p_fcf_value = calculate_p_fcf(ticker)
            results.append({'Ticker': ticker, 'P/FCF': p_fcf_value})
        except Exception as e:
            print(f"Error processing {ticker}: {e}")

    df = pd.DataFrame(results)
    df.to_csv('p_fcf_data.csv', index=False)
    return df

# Example Usage
tickers = ["NDAQ", "LRCX", "WST", "ASML", "ADBE", "NVDA", "AAPL", "GOOG", "GOOGL", "AMD", "PYPL"]  # Add your tickers here
df = export_p_fcf_data(tickers)
print(df)