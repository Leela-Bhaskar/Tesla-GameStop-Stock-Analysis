import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

print("=== QUESTION 6: GameStop Stock Graph ===")

# Download GameStop data
gme_data = yf.download('GME', start='2010-01-01', end='2023-12-31')
gme_data.reset_index(inplace=True)

# Create make_graph function (same as before)
def make_graph(stock_data, title):
    plt.figure(figsize=(10, 6))
    plt.plot(stock_data['Date'], stock_data['Close'], linewidth=2, color='red')
    plt.title(title, fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Close Price USD', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

# Use make_graph function for GameStop
make_graph(gme_data, 'GameStop Historical Stock Prices')
print("GameStop stock graph displayed!")
