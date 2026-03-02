import yfinance as yf
import pandas as pd

# Define rating functions
def rate_fcf_yield(fcf_yield):
    if fcf_yield >= 0.10:
        return 'Great'
    elif 0.05 <= fcf_yield < 0.10:
        return 'Good'
    elif 0.02 <= fcf_yield < 0.05:
        return 'Moderate'
    else:
        return 'Low'

def rate_debt_to_equity(de_ratio):
    if de_ratio > 2:
        return 'High'
    elif 1 < de_ratio <= 2:
        return 'Moderate'
    else:
        return 'Low'

def rate_roic(roic):
    if roic >= 0.15:
        return 'Excellent'
    elif 0.10 <= roic < 0.15:
        return 'Good'
    elif 0.05 <= roic < 0.10:
        return 'Average'
    else:
        return 'Poor'

def rate_pe_ratio(pe_ratio):
    if pe_ratio > 25:
        return 'High'
    elif 15 < pe_ratio <= 25:
        return 'Moderate'
    elif pe_ratio <= 15:
        return 'Attractive'
    else:
        return 'N/A'

# Function to calculate metrics for a given stock ticker
def calculate_metrics(ticker):
    try:
        stock = yf.Ticker(ticker)
        bs = stock.balance_sheet
        cf = stock.cashflow
        fin = stock.financials

        market_cap = stock.info['marketCap']
        pe_ratio = stock.info.get('trailingPE', None)

        # Use iloc and get_loc for safe indexing
        operating_cash_flow = cf.loc['Operating Cash Flow'].iloc[0]
        capital_expenditure = cf.loc['Capital Expenditure'].iloc[0]
        net_income = fin.loc['Net Income'].iloc[0]
        total_debt = bs.loc['Total Debt'].iloc[0]
        total_equity = bs.loc['Stockholders Equity'].iloc[0]

        fcf = operating_cash_flow - capital_expenditure
        fcf_yield = fcf / market_cap if market_cap else None
        debt_equity_ratio = total_debt / total_equity if total_equity else None
        roic = net_income / (total_debt + total_equity)

        # Placeholder for additional metrics
        latest_4_years_fcf = 0  # Placeholder
        latest_4_quarters_fcf = 0  # Placeholder
        one_year_projection = 0  # Placeholder
        five_year_projection = 0  # Placeholder

        return {
            'Market Cap': market_cap,
            'P/E Ratio': pe_ratio,
            'P/E Rating': rate_pe_ratio(pe_ratio),
            'FCF': fcf,
            'FCF Yield': fcf_yield,
            'FCF Yield Rating': rate_fcf_yield(fcf_yield),
            'Debt to Equity Ratio': debt_equity_ratio,
            'Debt to Equity Rating': rate_debt_to_equity(debt_equity_ratio),
            'ROIC': roic,
            'ROIC Rating': rate_roic(roic),
            'Latest 4 Years FCF': latest_4_years_fcf,
            'Latest 4 Quarters FCF': latest_4_quarters_fcf,
            '1 Year Projection': one_year_projection,
            '5 Year Projection': five_year_projection,
            'Latest 4 Years FCF Yield': rate_fcf_yield(latest_4_years_fcf / market_cap),
            'Latest 4 Quarters FCF Yield': rate_fcf_yield(latest_4_quarters_fcf / market_cap),
            'Latest 4 Years FCF Rating': rate_fcf_yield(latest_4_years_fcf / market_cap),
            'Latest 4 Quarters FCF Rating': rate_fcf_yield(latest_4_quarters_fcf / market_cap),
            '1 Year Rating': 'N/A',  # Placeholder for projection rating
            '5 Year Rating': 'N/A'   # Placeholder for projection rating
        }
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None

# List of stock tickers to analyze
tickers = ['NDAQ', 'ASML', 'MSCI', 'WST', 'NOW', 'LRCX', 'NVDA', 'AMD', 'NU', 'ADBE']
data = []

# Loop through each ticker and calculate metrics
for ticker in tickers:
    metrics = calculate_metrics(ticker)
    if metrics:
        data.append([ticker] + list(metrics.values()))

# Define the DataFrame columns
columns = ['Ticker', 'Market Cap', 'P/E Ratio', 'P/E Rating', 'FCF', 'FCF Yield', 'FCF Yield Rating',
           'Debt to Equity Ratio', 'Debt to Equity Rating', 'ROIC', 'ROIC Rating',
           'Latest 4 Years FCF', 'Latest 4 Quarters FCF', '1 Year Projection', '5 Year Projection',
           'Latest 4 Years FCF Yield', 'Latest 4 Quarters FCF Yield', 'Latest 4 Years FCF Rating',
           'Latest 4 Quarters FCF Rating', '1 Year Rating', '5 Year Rating']

# Create DataFrame and export to CSV
df = pd.DataFrame(data, columns=columns)
df.to_csv('financial_data.csv', index=False)
print("Data exported to financial_data.csv")