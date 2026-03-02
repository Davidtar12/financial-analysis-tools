import yfinance as yf
import pandas as pd
import numpy as np
import time
import json
import matplotlib.pyplot as plt

# Load sector cache if it exists
try:
    with open('sector_cache.json', 'r') as f:
        sectors_cached = json.load(f)
except FileNotFoundError:
    sectors_cached = {}

# Define your list of symbols (both U.S. and non-U.S. companies)
symbols = ["CNI", "NVO", "TSM", "AAPL", "GOOG", "MSFT"]

# Initialize dictionary to store P/E ratios and sectors
pe_data = []
sectors = {}

# Function to fetch sector data and P/E ratios with error handling and rate-limiting
for symbol in symbols:
    # Modify symbol for non-U.S. companies
    modified_symbol = symbol.replace('.', '-')

    if modified_symbol in sectors_cached:
        sector = sectors_cached[modified_symbol]
    else:
        try:
            stock = yf.Ticker(modified_symbol)
            sector = stock.info.get('sector', 'Unknown')  # Default to 'Unknown' if sector is missing
            pe_ratio = stock.info.get('trailingPE', np.nan)  # Fetch P/E ratio

            # If P/E ratio is unavailable, assign np.nan
            if np.isnan(pe_ratio):
                pe_ratio = np.nan
            pe_data.append({'symbol': modified_symbol, 'pe_ratio': pe_ratio, 'sector': sector})

            # Cache the sector data
            sectors_cached[modified_symbol] = sector
        except Exception as e:
            print(f"Error fetching data for {modified_symbol}: {e}")
            sector = 'Unknown'
            pe_data.append({'symbol': modified_symbol, 'pe_ratio': np.nan, 'sector': sector})
        time.sleep(1)  # Rate-limiting to avoid too many requests in a short time

# Save the updated sector cache
with open('sector_cache.json', 'w') as f:
    json.dump(sectors_cached, f)

# Create DataFrame from collected data
df = pd.DataFrame(pe_data)

# Create a plot
fig, ax = plt.subplots(figsize=(10, 8))

# Plot P/E ratios
for index, row in df.iterrows():
    ax.barh(row['symbol'], row['pe_ratio'], label=row['sector'], alpha=0.7)

# Labeling the chart
ax.set_xlabel('P/E Ratio')
ax.set_ylabel('Company')
ax.set_title('P/E Ratios by Company')

# Show legend and chart
ax.legend(title="Sector")
plt.tight_layout()
plt.show()
