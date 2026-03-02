import yfinance as yf
import pandas as pd


def get_sector_tickers():
    # Get all tickers from Yahoo Finance
    tickers = pd.read_html('https://en.wikipedia.org/wiki/List_of_S%26P_500_companies')[0]
    return tickers.set_index('Symbol')['GICS Sector'].to_dict()


def get_sector_pe(tickers):
    sector_pe = {}
    sector_count = {}

    for ticker, sector in tickers.items():
        try:
            stock = yf.Ticker(ticker)
            pe_ratio = stock.info.get('trailingPE')

            if pe_ratio and pe_ratio > 0:  # Ensure PE is positive and exists
                if sector not in sector_pe:
                    sector_pe[sector] = 0
                    sector_count[sector] = 0

                sector_pe[sector] += pe_ratio
                sector_count[sector] += 1
        except Exception as e:
            print(f"Error fetching data for {ticker}: {e}")

    # Calculate average PE for each sector
    avg_sector_pe = {sector: sector_pe[sector] / sector_count[sector]
                     for sector in sector_pe if sector_count[sector] > 0}

    return avg_sector_pe


def main():
    print("Fetching sector tickers...")
    tickers = get_sector_tickers()

    print("Calculating average P/E ratios for each sector...")
    avg_sector_pe = get_sector_pe(tickers)

    print("\nAverage P/E Ratios by Sector:")
    for sector, pe in sorted(avg_sector_pe.items()):
        print(f"{sector}: {pe:.2f}")


if __name__ == "__main__":
    main()