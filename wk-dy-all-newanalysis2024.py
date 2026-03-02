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

def calculate_and_rate_fcf_yield(fcf_values, market_cap):
    fcf_yield = (fcf_values.sum() / (len(fcf_values) * market_cap)) * 100
    return fcf_yield, rate_fcf_yield(fcf_yield)

def rate_fcf_projection(fcf):
    if fcf < 0:
        return 'Awful'
    elif 0 <= fcf < 1000000000:
        return 'Bad'
    elif 1000000000 <= fcf < 5000000000:
        return 'Good'
    else:
        return 'Great'

def rate_p_fcf(p_fcf):
    if p_fcf < 8:
        return 'Undervalued'
    elif 8 <= p_fcf <= 15:
        return 'Fair Valued'
    elif 15 < p_fcf <= 20:
        return 'Overvalued'
    elif 20 < p_fcf <= 25:
        return 'Highly Overvalued'
    else:
        return 'Extremely Overvalued'

def calculate_p_fcf(ticker):
    stock = yf.Ticker(ticker)
    market_price = stock.info['currentPrice']

    cf = stock.cashflow
    operating_cash_flow = cf.loc['Operating Cash Flow'].iloc[0]
    capital_expenditure = cf.loc['Capital Expenditure'].iloc[0]
    free_cash_flow = operating_cash_flow - capital_expenditure

    p_fcf = market_price / (free_cash_flow / stock.info['sharesOutstanding'])
    return p_fcf

def calculate_metrics(ticker):
    try:
        stock = yf.Ticker(ticker)
        bs = stock.balance_sheet
        cf = stock.cashflow
        fin = stock.financials

        market_cap = stock.info['marketCap']
        pe_ratio = stock.info.get('trailingPE', None)
        forward_pe_ratio = stock.info.get('forwardPE', None)
        dividend_yield = stock.info.get('dividendYield', None)
        beta = stock.info.get('beta', None)

        operating_cash_flow = cf.loc['Operating Cash Flow'].iloc[0]
        capital_expenditure = cf.loc['Capital Expenditure'].iloc[0]
        net_income = fin.loc['Net Income'].iloc[0]
        total_debt = bs.loc['Total Debt'].iloc[0]
        total_equity = bs.loc['Stockholders Equity'].iloc[0]

        fcf = operating_cash_flow - capital_expenditure
        fcf_yield = fcf / market_cap if market_cap else None
        debt_equity_ratio = total_debt / total_equity if total_equity else None
        roic = net_income / (total_debt + total_equity) if (total_debt + total_equity) else None

        p_fcf = calculate_p_fcf(ticker)
        p_fcf_rating = rate_p_fcf(p_fcf)

        return {
            'Ticker': ticker,
            'Dividend Yield': dividend_yield,
            'P/E Ratio': pe_ratio,
            'Forward P/E Ratio': forward_pe_ratio,
            'P/FCF': p_fcf,
            'FCF Yield': fcf_yield,
            'ROIC': roic,
            'Debt-to-Equity': debt_equity_ratio,
            'Beta': beta
        }
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None

# List of tickers
tickers = ['QCOM','MCD', 'AVGO']

# Fetch financial metrics
data = []
for ticker in tickers:
    metrics = calculate_metrics(ticker)
    if metrics:
        data.append(list(metrics.values()))

# Export to Excel
columns = ['Ticker', 'Dividend Yield', 'P/E Ratio', 'Forward P/E Ratio', 'P/FCF', 'FCF Yield', 'ROIC', 'Debt-to-Equity', 'Beta']
df = pd.DataFrame(data, columns=columns)
df.to_excel('financial_metrics.xlsx', index=False)
print("Data exported to financial_metrics.xlsx")