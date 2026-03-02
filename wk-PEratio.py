import yfinance as yf

def rate_pe_ratio(pe_ratio):
    if pe_ratio > 25:
        return 'Too High to Buy'
    elif 15 < pe_ratio <= 25:
        return 'Medium to Buy'
    elif pe_ratio <= 15:
        return 'Great Low Value to Buy'
    else:
        return 'N/A'  # For negative or undefined P/E ratios

# Define the ticker symbol
ticker_symbol = 'SHOP'  # Replace with your desired stock

# Fetch the stock data
stock = yf.Ticker(ticker_symbol)

# Get the P/E ratio
pe_ratio = stock.info.get('trailingPE')

# Rate the P/E ratio
pe_rating = rate_pe_ratio(pe_ratio)

print(f"Ticker: {ticker_symbol}")
print(f"P/E Ratio: {pe_ratio}")
print(f"Rating: {pe_rating}")
print("\nRating Legend:")
print("Too High to Buy: P/E > 25, might indicate overvaluation.")
print("Medium to Buy: 15 < P/E ≤ 25, potentially fairly valued.")
print("Great Low Value to Buy: P/E ≤ 15, might indicate undervaluation.")