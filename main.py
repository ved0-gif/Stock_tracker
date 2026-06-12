import yfinance as yf

print("=== Stock Price Tracker ===")

ticker = input("Enter stock symbol (e.g. AAPL, TSLA, MSFT): ").upper()

try:
    stock = yf.Ticker(ticker)

    info = stock.info

    print("\nStock Information")
    print("-" * 30)
    print("Company:", info.get("longName", "N/A"))
    print("Symbol:", ticker)
    print("Current Price:", info.get("currentPrice", "N/A"))
    print("Previous Close:", info.get("previousClose", "N/A"))
    print("Day High:", info.get("dayHigh", "N/A"))
    print("Day Low:", info.get("dayLow", "N/A"))
    print("Market Cap:", info.get("marketCap", "N/A"))

except Exception as e:
    print("Error:", e)