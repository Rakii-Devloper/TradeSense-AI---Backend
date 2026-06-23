import yfinance as yf

symbol = "BEL.NS"
print(f"Attempting to fetch data for {symbol}...")

ticker = yf.Ticker(symbol)
df = ticker.history(
    period="1mo", 
    interval="1d", 
    timeout=10,
    headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15'}
)

if df.empty:
    print("❌ FAILED: Fetched DataFrame is empty.")
    # Let's inspect the underlying info to see if it connects to Yahoo Finance at all
    print("Tiker info check:", ticker.info)
else:
    print(f"✅ SUCCESS: Fetched {len(df)} rows of data.")
    print("Last 5 rows:")
    print(df.tail())