import pandas as pd

def merge_ticker_data(tickers_file, foundation_file, output_file):
    # Read the tickers file
    tickers_df = pd.read_csv(tickers_file, sep='\t')  # Update the separator if needed

    # Read the foundation dates file
    foundation_df = pd.read_csv(foundation_file, sep='\t')  # Update the separator if needed

    # Merging the data on ticker symbol
    merged_df = tickers_df.merge(foundation_df[['Symbol', 'Founded']], left_on='Ticker', right_on='Symbol', how='left')

    # Dropping the extra 'Symbol' column after merge
    merged_df.drop('Symbol', axis=1, inplace=True)

    # Exporting the merged data to a new text file
    merged_df.to_csv(output_file, sep='\t', index=False)

    print(f"Data exported to '{output_file}'")

# Example usage
merge_ticker_data(r"C:\Users\USERNAME\Downloads\Project\stock_performance_comparison-percent.txt", r"C:\Users\USERNAME\Downloads\Project\table_0.txt", r"C:\Users\USERNAME\Downloads\Project\merged_tickers_foundation_dates.txt")