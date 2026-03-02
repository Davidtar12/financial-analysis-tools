import yfinance as yf
import pandas as pd

# Function to calculate and rate FCF yield
def calculate_and_rate_fcf_yield(fcf_values, market_cap):
    fcf_yield = (fcf_values.sum() / (len(fcf_values) * market_cap)) * 100  # Calculate average annual FCF yield
    return fcf_yield, rate_fcf_yield(fcf_yield)

# Function to rate FCF yield
def rate_fcf_yield(fcf_yield):
    if fcf_yield > 10:
        return 'Great'
    elif 5 <= fcf_yield <= 10:
        return 'Good'
    else:
        return 'Poor'

# Function to rate FCF projection
def rate_fcf_projection(fcf):
    if fcf < 0:
        return 'Awful'
    elif 0 <= fcf < 1000000000:  # Example threshold: 1 billion
        return 'Bad'
    elif 1000000000 <= fcf < 5000000000:  # Example threshold: 5 billion
        return 'Good'
    else:
        return 'Great'

# List of tickers you want to analyze
tickers = ["NDAQ", "ASML", "MSCI", "WST", "NOW", "LRCX", "SHOP", "NVDA", "AMD", "NU", "ADBE"]

# Assuming a constant growth rate for FCF projection
growth_rate = 0.05  # Example: 5% growth rate

# Initialize an empty list for storing row data
rows_list = []

# Process each ticker
for ticker_symbol in tickers:
    ticker = yf.Ticker(ticker_symbol)

    # Get cash flow statements and market cap
    annual_cash_flow = ticker.cashflow
    quarterly_cash_flow = ticker.quarterly_cashflow
    market_cap = ticker.info['marketCap']

    # Calculate Current FCF
    current_fcf = annual_cash_flow.loc['Free Cash Flow'].iloc[0]

    # Calculate FCF for the last 4 years and 4 quarters
    annual_fcf_values = annual_cash_flow.loc['Free Cash Flow'].head(4)
    quarterly_fcf_values = quarterly_cash_flow.loc['Free Cash Flow'].head(4)

    # Calculate and rate FCF Yields
    annual_fcf_yield, annual_fcf_yield_rating = calculate_and_rate_fcf_yield(annual_fcf_values, market_cap)
    quarterly_fcf_yield, quarterly_fcf_yield_rating = calculate_and_rate_fcf_yield(quarterly_fcf_values, market_cap)

    # Project Future FCF
    fcf_1_year = current_fcf * (1 + growth_rate)
    fcf_5_year = current_fcf * ((1 + growth_rate) ** 5)

    # Rate the projections
    fcf_1_year_rating = rate_fcf_projection(fcf_1_year)
    fcf_5_year_rating = rate_fcf_projection(fcf_5_year)

    # Create a dictionary for the row
    row = {
        "Ticker": ticker_symbol,
        "Current FCF": current_fcf,
        "Latest 4 Years FCF": annual_fcf_values.tolist(),
        "Latest 4 Quarters FCF": quarterly_fcf_values.tolist(),
        "1 Year Projection": fcf_1_year,
        "5 Year Projection": fcf_5_year,
        "Latest 4 Years FCF Yield": annual_fcf_yield,
        "Latest 4 Quarters FCF Yield": quarterly_fcf_yield,
        "Latest 4 Years FCF Rating": annual_fcf_yield_rating,
        "Latest 4 Quarters FCF Rating": quarterly_fcf_yield_rating,
        "1 Year Rating": fcf_1_year_rating,
        "5 Year Rating": fcf_5_year_rating
    }

    # Append the row dictionary to the rows list
    rows_list.append(row)

# Create a DataFrame from the rows list
results_df = pd.DataFrame(rows_list)

# Export the DataFrame to a text file
output_file = "fcf_data_with_complete_analysis.txt"
results_df.to_csv(output_file, sep='\t', index=False)

print(f"Data exported to {output_file}")