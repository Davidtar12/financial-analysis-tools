# financial-analysis-tools

Fundamental stock analysis scripts: FCF yield, P/E, ROIC, dividend yield vs S&P 500, composite stock scoring.

## Scripts

| Script | Description |
|--------|-------------|
| `wk-FCFYIELD.py` | Calculates Free Cash Flow yield for a list of tickers; flags undervalued stocks |
| `wk-multiple-fcf-pe-roic-pfcf-rating-final.py` | Multi-metric scorer: FCF yield, P/E, ROIC, P/FCF — outputs composite rating vs S&P 500 |
| `wk-div-yd-vs-sp-500.py` | Compares dividend yield of a stock against the current S&P 500 average yield |
| `wk-10yearstockanalysis.py` | 10-year fundamental trend analysis: revenue, earnings, FCF over time |
| `wk-stockrating2-vsSP500.py` | Composite stock rating benchmarked against S&P 500 median metrics |
| `wk-sector.py` | Aggregates and compares fundamentals at the sector level |

## Prerequisites

- Python 3.9+
- yfinance (for most scripts)
- Internet connection for live data

## Setup

```bash
pip install -r requirements.txt
```

No API key required for basic use — yfinance fetches public data.

## Usage

```bash
# FCF yield screener
python wk-FCFYIELD.py

# Full multi-metric score
python wk-multiple-fcf-pe-roic-pfcf-rating-final.py

# 10-year analysis
python wk-10yearstockanalysis.py
```

Edit the `tickers` list at the top of each script.

## Notes

> **Yahoo Finance (yfinance):** Fundamental data (FCF, P/E, ROIC) is fetched from Yahoo Finance. This may be unreliable as of 2024+ due to API changes by Yahoo. Results should be cross-checked with a paid data source (Alpha Vantage, Polygon, FMP) for production use.

## Built with

Python · yfinance · pandas  
AI-assisted development (Claude, GitHub Copilot) — architecture, requirements, QA validation and debugging by me.
