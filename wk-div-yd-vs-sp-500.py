import yfinance as yf


def get_dividend_yield(ticker):
    try:
        stock = yf.Ticker(ticker)
        dividend_yield = stock.info.get('dividendYield')
        if dividend_yield is None:
            # If dividendYield is not available, calculate it manually
            dividends = stock.dividends
            if not dividends.empty:
                recent_dividend = dividends.iloc[-1]
                current_price = stock.history(period="1d")['Close'].iloc[-1]
                dividend_yield = (recent_dividend * 4) / current_price  # Assuming quarterly dividends
            else:
                dividend_yield = 0
        return dividend_yield
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return None


def compare_yield(stock_yield, voo_yield):
    if stock_yield > voo_yield:
        return "Better"
    elif stock_yield < voo_yield:
        return "Worse"
    else:
        return "Equal"


def main():
    stock_tickers = ["AAPL", "MSFT", "JNJ", "KO"]  # Add or modify tickers as needed
    voo_ticker = "VOO"

    voo_dividend_yield = get_dividend_yield(voo_ticker)

    if voo_dividend_yield is not None:
        print(f"{voo_ticker} Dividend Yield: {voo_dividend_yield:.2%}\n")

        for ticker in stock_tickers:
            stock_dividend_yield = get_dividend_yield(ticker)

            if stock_dividend_yield is not None:
                comparison = compare_yield(stock_dividend_yield, voo_dividend_yield)

                print(f"Stock Ticker: {ticker}")
                print(f"Dividend Yield: {stock_dividend_yield:.2%}")
                print(f"Comparison to {voo_ticker}: {comparison}")
                print()  # Add a blank line for readability
            else:
                print(f"Unable to retrieve data for {ticker}")
                print()
    else:
        print(f"Unable to retrieve data for {voo_ticker}. Comparisons cannot be made.")


if __name__ == "__main__":
    main()