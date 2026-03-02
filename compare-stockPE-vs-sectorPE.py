import yfinance as yf
import pandas as pd
from yahooquery import Screener
import json
import os
from tqdm import tqdm
from datetime import datetime, timedelta

SECTOR_PE_CACHE_FILE = 'sector_pe_cache.json'
CACHE_EXPIRY_DAYS = 7  # Cache expires after 7 days


def load_cache(cache_file):
    """Load cached data if it exists and is not expired."""
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            cache_data = json.load(f)
        if datetime.now() - datetime.fromisoformat(cache_data['timestamp']) < timedelta(days=CACHE_EXPIRY_DAYS):
            return cache_data['data']
    return None


def save_cache(cache_file, data):
    """Save data to cache file with a timestamp."""
    cache_data = {
        'timestamp': datetime.now().isoformat(),
        'data': data
    }
    with open(cache_file, 'w') as f:
        json.dump(cache_data, f)


def get_sector_tickers():
    """Get tickers for each sector using Yahoo Finance screener."""
    sectors = [
        "Basic Materials", "Communication Services", "Consumer Cyclical", "Consumer Defensive",
        "Energy", "Financial Services", "Healthcare", "Industrials", "Real Estate",
        "Technology", "Utilities"
    ]
    sector_tickers = {}
    s = Screener()

    # Check available screeners
    available_screeners = s.available_screeners
    print("Available Screeners:", available_screeners)

    for sector in sectors:
        print(f"Fetching tickers for {sector}...")
        screener_id = f'sector__{sector.lower().replace(" ", "_")}'
        if screener_id in available_screeners:
            screen = s.get_screeners(screener_id, count=100)
            tickers = [quote['symbol'] for quote in screen[screener_id]['quotes']]
            sector_tickers[sector] = tickers
        else:
            print(f"Screener ID {screener_id} is not valid. Skipping {sector}.")
    return sector_tickers


def calculate_sector_pe(sector_tickers):
    """Calculate average P/E ratios for each sector."""
    cached_data = load_cache(SECTOR_PE_CACHE_FILE)
    if cached_data:
        print("Using cached sector P/E data.")
        return cached_data

    print("Calculating fresh sector P/E ratios...")
    sector_pe = {}
    for sector, tickers in tqdm(sector_tickers.items(), desc="Calculating sector P/E ratios"):
        pe_sum = 0
        pe_count = 0
        for ticker in tickers[:30]:  # Limit to 30 tickers per sector to avoid long processing times
            try:
                stock = yf.Ticker(ticker)
                pe_ratio = stock.info.get('trailingPE')
                if pe_ratio and pe_ratio > 0:
                    pe_sum += pe_ratio
                    pe_count += 1
            except Exception as e:
                print(f"Error fetching data for {ticker}: {str(e)}")

        if pe_count > 0:
            sector_pe[sector] = pe_sum / pe_count

    save_cache(SECTOR_PE_CACHE_FILE, sector_pe)
    return sector_pe


def compare_ticker_vs_sector(tickers_to_compare, sector_pe):
    """Compare P/E ratios of tickers to their sector average P/E ratios."""
    results = []
    for ticker in tickers_to_compare:
        try:
            stock = yf.Ticker(ticker)
            stock_info = stock.info
            sector = stock_info.get('sector')
            pe_ratio = stock_info.get('trailingPE')
            if sector and pe_ratio and pe_ratio > 0:
                sector_avg_pe = sector_pe.get(sector)
                if sector_avg_pe:
                    comparison = "more expensive" if pe_ratio > sector_avg_pe else "more affordable"
                    result = (
                        f"{ticker} ({stock_info.get('longName', 'Unknown')}): P/E {pe_ratio:.2f}\n"
                        f"- Sector: {sector}\n"
                        f"- Sector Avg P/E: {sector_avg_pe:.2f}\n"
                        f"- Comparison: {comparison} than sector average"
                    )
                else:
                    result = f"{ticker} ({stock_info.get('longName', 'Unknown')}): Sector P/E data not available"
            else:
                result = f"{ticker} ({stock_info.get('longName', 'Unknown')}): P/E or sector data not available"
        except Exception as e:
            result = f"Error processing {ticker}: {str(e)}"
        results.append(result)
    return results


def main():
    tickers_to_compare = ['UTHR']  # Example tickers

    print("Fetching sector tickers...")
    sector_tickers = get_sector_tickers()

    print("Calculating average P/E ratios for each sector...")
    sector_pe = calculate_sector_pe(sector_tickers)

    print("\nComparing tickers to their sector average P/E ratios...")
    results = compare_ticker_vs_sector(tickers_to_compare, sector_pe)

    for result in results:
        print(result)
        print()  # Add a blank line between results for readability


if __name__ == "__main__":
    main()