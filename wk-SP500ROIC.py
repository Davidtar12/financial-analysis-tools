import yfinance as yf
import pandas as pd

def rate_roic(roic):
    if roic >= 0.15:
        return 'Excellent'
    elif 0.10 <= roic < 0.15:
        return 'Good'
    elif 0.05 <= roic < 0.10:
        return 'Average'
    else:
        return 'Poor'

def calculate_roic(ticker):
    try:
        stock = yf.Ticker(ticker)
        bs = stock.balance_sheet
        fin = stock.financials

        net_income = fin.loc['Net Income'].iloc[0]
        total_debt = bs.loc['Total Debt'].iloc[0]
        total_equity = bs.loc['Stockholders Equity'].iloc[0]

        invested_capital = total_debt + total_equity
        roic = net_income / invested_capital if invested_capital else None

        return roic, rate_roic(roic) if roic else 'N/A'
    except Exception as e:
        print(f"Error processing {ticker}: {e}")
        return None, 'N/A'

# List of S&P 500 tickers
tickers = [
    'MSFT', 'AAPL', 'AMZN', 'NVDA', 'GOOGL', 'META', 'GOOG', 'BRK-B', 'TSLA', 'LLY', 'JPM', 'UNH', 'AVGO', 'V', 'XOM', 'JNJ', 'PG', 'MA', 'HD', 'MRK', 'COST', 'ABBV', 'ADBE', 'CVX', 'CRM', 'AMD', 'BAC', 'KO', 'PEP', 'WMT', 'ACN', 'NFLX', 'MCD', 'TMO', 'CSCO', 'INTC', 'LIN', 'ABT', 'WFC', 'CMCSA', 'DIS', 'INTU', 'PFE', 'AMGN', 'ORCL', 'VZ', 'QCOM', 'DHR', 'TXN', 'PM', 'CAT', 'IBM', 'UNP', 'NOW', 'SPGI', 'GE', 'COP', 'HON', 'BA', 'NEE', 'NKE', 'GS', 'AMAT', 'LOW', 'RTX', 'PLD', 'T', 'UBER', 'BKNG', 'MS', 'UPS', 'ISRG', 'MDT', 'ELV', 'BLK', 'AXP', 'VRTX', 'SBUX', 'DE', 'TJX', 'BMY', 'GILD', 'CVS', 'C', 'SYK', 'LMT', 'SCHW', 'AMT', 'MDLZ', 'LRCX', 'ADP', 'PGR', 'REGN', 'ETN', 'MMC', 'ADI', 'MU', 'CB', 'CI', 'ZTS', 'PANW', 'BX', 'BSX', 'TMUS', 'FI', 'SO', 'DUK', 'KLAC', 'SNPS', 'EQIX', 'MO', 'ICE', 'CME', 'BDX', 'SLB', 'CDNS', 'SHW', 'ITW', 'EOG', 'USB', 'CSX', 'NOC', 'PYPL', 'CL', 'TGT', 'WM', 'MCK', 'PNC', 'ANET', 'CMG', 'ABNB', 'APD', 'FCX', 'MMM', 'MPC', 'MCO', 'AON', 'PH', 'PSX', 'APH', 'FDX', 'GD', 'HUM', 'LULU', 'MAR', 'ROP', 'HCA', 'TT', 'TDG', 'ORLY', 'NXPI', 'EMR', 'PXD', 'NSC', 'MSI', 'COF', 'TFC', 'CTAS', 'ADSK', 'GM', 'DXCM', 'PCAR', 'ECL', 'CCI', 'WELL', 'AJG', 'SRE', 'AIG', 'PSA', 'CARR', 'F', 'HLT', 'SPG', 'NEM', 'MCHP', 'ROST', 'EW', 'DHI', 'IDXX', 'AZO', 'AEP', 'AFL', 'VLO', 'TRV', 'WMB', 'MET', 'O', 'MSCI', 'MNST', 'NUE', 'KMB', 'TEL', 'OKE', 'CPRT', 'IQV', 'D', 'CNC', 'DLR', 'BK', 'STZ', 'HES', 'ALL', 'LHX', 'FTNT', 'A', 'JCI', 'AMP', 'DOW', 'OXY', 'PAYX', 'SYY', 'MRNA', 'CHTR', 'ADM', 'PCG', 'PRU', 'FIS', 'CEG', 'KVUE', 'BIIB', 'LEN', 'AME', 'URI', 'GIS', 'CTSH', 'EXC', 'GWW', 'YUM', 'OTIS', 'FAST', 'ODFL', 'COR', 'ROK', 'KMI', 'XEL', 'GPN', 'PPG', 'CMI', 'IT', 'CSGP', 'EXR', 'VRSK', 'RSG', 'ON', 'EA', 'VICI', 'CTVA', 'DD', 'BKR', 'ED', 'EL', 'KDP', 'HAL', 'PEG', 'MLM', 'IR', 'KHC', 'ANSS', 'GEHC', 'EFX', 'KR', 'PWR', 'VMC', 'DG', 'RCL', 'CDW', 'DVN', 'HSY', 'DLTR', 'ACGL', 'FICO', 'DFS', 'MPWR', 'EIX', 'FANG', 'KEYS', 'WEC', 'XYL', 'SBAC', 'HPQ', 'CBRE', 'DAL', 'WST', 'CAH', 'AVB', 'AWK', 'ZBH', 'FTV', 'RMD', 'WBD', 'MTD', 'TTWO', 'WTW', 'WY', 'HIG', 'LYB', 'FITB', 'STT', 'TSCO', 'TROW', 'APTV', 'GLW', 'ULTA', 'BR', 'CHD', 'DTE', 'MTB', 'HPE', 'WAB', 'NVR', 'PHM', 'EBAY', 'ETR', 'ES', 'MOH', 'STE', 'HWM', 'RJF', 'EQR', 'ILMN', 'TDY', 'DOV', 'BAX', 'PPL', 'FLT', 'IFF', 'ARE', 'BLDR', 'PTC', 'EXPE', 'IRM', 'FE', 'INVH', 'DRI', 'VTR', 'ALGN', 'GPC', 'AEE', 'CTRA', 'NDAQ', 'LH', 'LVS', 'TRGP', 'GRMN', 'HBAN', 'CBOE', 'CNP', 'COO', 'WAT', 'WBA', 'EXPD', 'RF', 'BALL', 'NTAP', 'STLD', 'FSLR', 'AXON', 'VRSN', 'ATO', 'CLX', 'PFG', 'FDS', 'HOLX', 'AKAM', 'CCL', 'OMC', 'NTRS', 'CMS', 'LUV', 'TYL', 'HUBB', 'EPAM', 'BRO', 'VLTO', 'SWKS', 'CINF', 'MKC', 'JBL', 'J', 'SYF', 'TER', 'WDC', 'EG', 'ALB', 'ESS', 'IEX', 'ENPH', 'JBHT', 'DGX', 'AVY', 'TSN', 'EQT', 'CFG', 'STX', 'MAA', 'TXT', 'LW', 'PKG', 'CF', 'SWK', 'MAS', 'LDOS', 'SNA', 'K', 'CE', 'WRB', 'POOL', 'BBY', 'HST', 'BG', 'AMCR', 'DPZ', 'PODD', 'VTRS', 'UAL', 'MRO', 'KEY', 'CAG', 'NDSN', 'RVTY', 'ZBRA', 'SJM', 'LNT', 'L', 'IP', 'TRMB', 'GEN', 'IPG', 'LYV', 'AES', 'KIM', 'LKQ', 'MGM', 'EVRG', 'JKHY', 'INCY', 'ROL', 'NRG', 'TFX', 'UDR', 'TAP', 'CRL', 'KMX', 'MOS', 'TECH', 'PNR', 'NI', 'PEAK', 'ALLE', 'WRK', 'REG', 'CPT', 'EMN', 'MKTX', 'BBWI', 'GL', 'FFIV', 'APA', 'QRVO', 'MTCH', 'CHRW', 'HII', 'BF.B', 'CDAY', 'BXP', 'PAYC', 'HSIC', 'CZR', 'AOS', 'JNPR', 'AAL', 'UHS', 'WYNN', 'NWSA', 'ETSY', 'HRL', 'RHI', 'TPR', 'AIZ', 'CPB', 'CTLT', 'BEN', 'PNW', 'IVZ', 'BWA', 'FMC', 'XRAY', 'FOXA', 'GNRC', 'FRT', 'CMA', 'NCLH', 'PARA', 'BIO', 'WHR', 'ZION', 'HAS', 'RL', 'DVA', 'VFC', 'MHK', 'FOX', 'NWS'
]

data = []

for ticker in tickers:
    roic, roic_rating = calculate_roic(ticker)
    if roic is not None:
        data.append([ticker, roic, roic_rating])

columns = ['Ticker', 'ROIC', 'ROIC Rating']
df = pd.DataFrame(data, columns=columns)
df.to_csv('roic_data.csv', index=False)
print("Data exported to roic_data.csv")