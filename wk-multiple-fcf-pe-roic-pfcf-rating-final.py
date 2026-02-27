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

        operating_cash_flow = cf.loc['Operating Cash Flow'].iloc[0]
        capital_expenditure = cf.loc['Capital Expenditure'].iloc[0]
        net_income = fin.loc['Net Income'].iloc[0]
        total_debt = bs.loc['Total Debt'].iloc[0]
        total_equity = bs.loc['Stockholders Equity'].iloc[0]

        fcf = operating_cash_flow - capital_expenditure
        fcf_yield = fcf / market_cap if market_cap else None
        debt_equity_ratio = total_debt / total_equity if total_equity else None
        roic = net_income / (total_debt + total_equity)

        annual_fcf_values = cf.loc['Free Cash Flow'].head(4)
        quarterly_fcf_values = cf.loc['Free Cash Flow'].head(4)

        annual_fcf_yield, annual_fcf_yield_rating = calculate_and_rate_fcf_yield(annual_fcf_values, market_cap)
        quarterly_fcf_yield, quarterly_fcf_yield_rating = calculate_and_rate_fcf_yield(quarterly_fcf_values, market_cap)

        growth_rate = 0.05
        fcf_1_year = fcf * (1 + growth_rate)
        fcf_5_year = fcf * ((1 + growth_rate) ** 5)
        fcf_1_year_rating = rate_fcf_projection(fcf_1_year)
        fcf_5_year_rating = rate_fcf_projection(fcf_5_year)

        p_fcf = calculate_p_fcf(ticker)
        p_fcf_rating = rate_p_fcf(p_fcf)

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
            'Latest 4 Years FCF': annual_fcf_values.sum(),
            'Latest 4 Quarters FCF': quarterly_fcf_values.sum(),
            '1 Year Projection': fcf_1_year,
            '5 Year Projection': fcf_5_year,
            'Latest 4 Years FCF Yield': annual_fcf_yield,
            'Latest 4 Quarters FCF Yield': quarterly_fcf_yield,
            'Latest 4 Years FCF Rating': annual_fcf_yield_rating,
            'Latest 4 Quarters FCF Rating': quarterly_fcf_yield_rating,
            '1 Year Rating': fcf_1_year_rating,
            '5 Year Rating': fcf_5_year_rating,
            'P/FCF': p_fcf,
            'P/FCF Rating': p_fcf_rating
        }
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None

tickers = ['MSFT', 'AXP', 'V', 'MA', 'COST', 'NVDA', 'AMD', 'LRCX', 'TER', 'ADI', 'SWKS', 'NXPI', 'SNPS', 'CDNS', 'SLAB', 'MPWR', 'LSCC', 'ENPH', 'EQIX', 'DLR', 'COR', 'GDS', 'VNET', 'IRM', 'TXN', 'SMCI', 'VLO', 'TRGP', 'CEG', 'NRG', 'MDLZ', 'GL', 'BKNG', 'TRV', 'DECK', 'KLAC', 'C', 'AMAT', 'INTU', 'GWRE', 'MKTX', 'TW', 'ZBH', 'ROK', 'YUM', 'CLX', 'TYL', 'CMCSA', 'STZ', 'CME', 'TMO', 'ADSK', 'ALLE', 'ECL', 'VEEV', 'ICE', 'VZ', 'TGT', 'WM', 'AVGO', 'TROW', 'MRK', 'MMC', 'SPGI', 'HD', 'AAPL', 'MU', 'TSM', 'OLED', 'INTC', 'QRVO', 'QCOM', 'SPOT', 'NDAQ', 'ASML', 'MSCI', 'WST', 'NOW', 'NU', 'ADBE', 'GOOG', 'GOOGL', 'IBM', 'PYPL', 'TSLA']
data = []

for ticker in tickers:
    metrics = calculate_metrics(ticker)
    if metrics:
        data.append([ticker] + list(metrics.values()))

columns = ['Ticker', 'Market Cap', 'P/E Ratio', 'P/E Rating', 'FCF', 'FCF Yield', 'FCF Yield Rating', 'Debt to Equity Ratio', 'Debt to Equity Rating', 'ROIC', 'ROIC Rating', 'Latest 4 Years FCF', 'Latest 4 Quarters FCF', '1 Year Projection', '5 Year Projection', 'Latest 4 Years FCF Yield', 'Latest 4 Quarters FCF Yield', 'Latest 4 Years FCF Rating', 'Latest 4 Quarters FCF Rating', '1 Year Rating', '5 Year Rating', 'P/FCF', 'P/FCF Rating']
df = pd.DataFrame(data, columns=columns)
df.to_csv('financial_datamorestocksapr24.csv', index=False)
print("Data exported to financial_data.csv")