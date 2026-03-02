import yfinance as yf

# List of tickers you want to analyze
tickers = ["NDAQ", "ASML", "MSCI", "WST", "NOW", "LRCX", "SHOP"]


# Function to rate FCF Yield
def rate_fcf_yield(fcf_yield):
    if fcf_yield > 10:
        return 'Great'
    elif 5 < fcf_yield <= 10:
        return 'Good'
    elif 0 < fcf_yield <= 5:
        return 'Moderate'
    else:
        return 'Poor'


# Process each ticker
for ticker_symbol in tickers:
    ticker = yf.Ticker(ticker_symbol)

    # Get cash flow statement
    cash_flow_statement = ticker.cashflow

    # Calculate Free Cash Flow (FCF)
    operating_cash_flow = cash_flow_statement.loc['Operating Cash Flow']
    capital_expenditures = cash_flow_statement.loc['Capital Expenditure']
    free_cash_flow = operating_cash_flow - capital_expenditures

    # Get Market Capitalization
    market_cap = ticker.info['marketCap']

    # Calculate FCF Yield (%)
    fcf_yield = (free_cash_flow.iloc[0] / market_cap) * 100

    # Rate the FCF Yield
    fcf_yield_rating = rate_fcf_yield(fcf_yield)

    print(f"Ticker: {ticker_symbol}")
    print(f"Free Cash Flow: {free_cash_flow.iloc[0]}")
    print(f"FCF Yield: {fcf_yield:.2f}%")
    print(f"Rating: {fcf_yield_rating}\n")