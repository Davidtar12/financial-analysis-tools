import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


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


def calculate_returns(ticker):
    end_date = datetime.now()
    start_date_5yr = end_date - timedelta(days=5 * 365)
    start_date_10yr = end_date - timedelta(days=10 * 365)

    data_5yr = yf.download(ticker, start=start_date_5yr, end=end_date)
    data_10yr = yf.download(ticker, start=start_date_10yr, end=end_date)

    if not data_5yr.empty and not data_10yr.empty:
        price_initial_5yr = data_5yr.iloc[0]['Open']
        price_final_5yr = data_5yr.iloc[-1]['Close']
        total_return_5yr = ((price_final_5yr - price_initial_5yr) / price_initial_5yr) * 100

        price_initial_10yr = data_10yr.iloc[0]['Open']
        price_final_10yr = data_10yr.iloc[-1]['Close']
        total_return_10yr = ((price_final_10yr - price_initial_10yr) / price_initial_10yr) * 100

        return {
            '5 Year Total Return (%)': total_return_5yr,
            '10 Year Total Return (%)': total_return_10yr,
        }
    else:
        return {
            'Error': 'Not enough data available'
        }


def rate_performance(ticker_return, voo_return):
    ratio = ticker_return / voo_return
    if ratio >= 1.5:
        return 'Much Better'
    elif 1.1 <= ratio < 1.5:
        return 'Better'
    elif 0.9 <= ratio < 1.1:
        return 'Similar'
    elif 0.5 <= ratio < 0.9:
        return 'Worse'
    else:
        return 'Much Worse'


tickers = ['MSFT', 'AXP', 'V', 'MA', 'COST', 'NVDA']
data = []

voo_returns = calculate_returns('VOO')

for ticker in tickers:
    metrics = calculate_metrics(ticker)
    if metrics:
        ticker_returns = calculate_returns(ticker)
        metrics['VOO 5 Year Total Return (%)'] = voo_returns['5 Year Total Return (%)']
        metrics['VOO 10 Year Total Return (%)'] = voo_returns['10 Year Total Return (%)']
        metrics[f'{ticker} 5 Year Total Return (%)'] = ticker_returns['5 Year Total Return (%)']
        metrics[f'{ticker} 10 Year Total Return (%)'] = ticker_returns['10 Year Total Return (%)']
        metrics[f'{ticker} 5 Year Performance vs VOO'] = rate_performance(ticker_returns['5 Year Total Return (%)'],
                                                                          voo_returns['5 Year Total Return (%)'])
        metrics[f'{ticker} 10 Year Performance vs VOO'] = rate_performance(ticker_returns['10 Year Total Return (%)'],
                                                                           voo_returns['10 Year Total Return (%)'])
        data.append([ticker] + list(metrics.values()))

columns = ['Ticker', 'Market Cap', 'P/E Ratio', 'P/E Rating', 'FCF', 'FCF Yield', 'FCF Yield Rating',
           'Debt to Equity Ratio', 'Debt to Equity Rating', 'ROIC', 'ROIC Rating', 'Latest 4 Years FCF',
           'Latest 4 Quarters FCF', '1 Year Projection', '5 Year Projection', 'Latest 4 Years FCF Yield',
           'Latest 4 Quarters FCF Yield', 'Latest 4 Years FCF Rating', 'Latest 4 Quarters FCF Rating', '1 Year Rating',
           '5 Year Rating', 'P/FCF', 'P/FCF Rating', 'VOO 5 Year Total Return (%)', 'VOO 10 Year Total Return (%)',
           'Ticker 5 Year Total Return (%)', 'Ticker 10 Year Total Return (%)', 'Ticker 5 Year Performance vs VOO',
           'Ticker 10 Year Performance vs VOO']

df = pd.DataFrame(data, columns=columns)
df.to_csv('financial_datamorestocksapr24.csv', index=False)
print("Data exported to financial_data.csv")