import requests

# Your Alpha Vantage API key
api_key = '***REDACTED***'

# List of stocks
stocks = [
    "ABNB", "HLT", "BKNG", "MAR", "NKE", "SKX", "GOOGL", "MELI", "MSFT", "EA",
    "EBAY", "SONY", "SPOT", "DIS", "AMD", "ADBE", "QCOM", "AVGO", "NVDA", "YUM",
    "DPZ", "MCD", "MDLZ", "QSR", "HSY", "K", "KHC", "NU", "NDAQ", "AXP", "MA", "V"
]

# Function to get dividend yield
def get_dividend_yield(ticker):
    url = f'https://www.alphavantage.co/query?function=OVERVIEW&symbol={ticker}&apikey={api_key}'
    response = requests.get(url)
    data = response.json()
    return data.get('DividendYield', None)

# Fetch dividend yield for each stock
for stock in stocks:
    yield_value = get_dividend_yield(stock)
    if yield_value is not None:
        print(f"{stock}: {yield_value}")
    else:
        print(f"{stock}: No dividend yield available")