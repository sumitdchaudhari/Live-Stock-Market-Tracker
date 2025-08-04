import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import time

def fetch_stock_data(symbol):
    # Get today's price history with 1-minute interval
    stock = yf.Ticker(symbol)
    df = stock.history(period="1d", interval="1m")
    return df

def plot_stock_chart(df, symbol):
    plt.clf()  # Clear previous chart
    plt.plot(df.index, df['Close'], marker='o', linestyle='-', color='blue')
    plt.title(f"{symbol} - Live Price Trend")
    plt.xlabel("Time")
    plt.ylabel("Price (₹)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.grid(True)
    plt.pause(1)  # Pause to update chart without closing

# Setup
symbol = input("Enter stock symbol (e.g. TCS.NS, AAPL, RELIANCE.NS): ").upper()

plt.ion()  # Interactive mode ON
print("📈 Live chart started. Close chart window to stop.\n")

try:
    while True:
        df = fetch_stock_data(symbol)
        if not df.empty:
            latest_price = df['Close'].iloc[-1]
            print(f"💰 {symbol} Current Price: ₹{latest_price:.2f}")
            plot_stock_chart(df.tail(5), symbol)  # Show last 20 minutes
        else:
            print("⚠️ No data received.")
        time.sleep(5)  # Refresh every 1 minute
except KeyboardInterrupt:
    print("🛑 Stopped by user.")
