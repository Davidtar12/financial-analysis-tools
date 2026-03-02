import yfinance as yf
import pandas as pd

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

def calculate_metrics(ticker):
    try:
        stock = yf.Ticker(ticker)
        balance_sheet = stock.balance_sheet
        cash_flow_statement = stock.cashflow
        financials = stock.financials

        market_cap = stock.info['marketCap']
        pe_ratio = stock.info.get('trailingPE', None)

        operating_cash_flow = cash_flow_statement.loc['Operating Cash Flow'].iloc[0]
        capital_expenditure = cash_flow_statement.loc['Capital Expenditure'].iloc[0]
        net_income = financials.loc['Net Income'].iloc[0]
        total_debt = balance_sheet.loc['Total Debt'].iloc[0]
        total_equity = balance_sheet.loc['Stockholders Equity'].iloc[0]

        fcf = operating_cash_flow - capital_expenditure
        fcf_yield = fcf / market_cap if market_cap else None
        debt_equity_ratio = total_debt / total_equity if total_equity else None
        roic = net_income / (total_debt + total_equity)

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
            'ROIC Rating': rate_roic(roic)
        }
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None

tickers = ['NDAQ', 'ASML', 'MSCI', 'WST', 'NOW', 'LRCX', 'NVDA', 'AMD', 'NU', 'ADBE']
data = []

for ticker in tickers:
    metrics = calculate_metrics(ticker)
    if metrics:
        data.append([ticker] + list(metrics.values()))

columns = ['Ticker', 'Market Cap', 'P/E Ratio', 'P/E Rating', 'FCF', 'FCF Yield', 'FCF Yield Rating', 'Debt to Equity Ratio', 'Debt to Equity Rating', 'ROIC', 'ROIC Rating']
df = pd.DataFrame(data, columns=columns)
df.to_csv('financial_data.csv', index=False)
print("Data exported to financial_data.csv")