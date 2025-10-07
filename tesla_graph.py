import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

print("=== QUESTION 5: Tesla Stock Graph ===")

# Step 1: Get Tesla data (we already have this from Question 1)
tesla_data = yf.download('TSLA', start='2010-01-01', end='2023-12-31')
tesla_data.reset_index(inplace=True)

# Step 2: Create the make_graph function
def make_graph(stock_data, title):
    """
    Function to create a stock price graph
    """
    plt.figure(figsize=(12, 6))
    plt.plot(stock_data['Date'], stock_data['Close'], linewidth=2)
    plt.title(title, fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Close Price (USD)', fontsize=12)
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

# Step 3: Use make_graph function with Tesla data and title
make_graph(tesla_data, 'Tesla Historical Stock
