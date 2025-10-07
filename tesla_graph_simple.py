import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

print("=== QUESTION 5: Tesla Stock Graph ===")

# Download Tesla data
tesla_data = yf.download('TSLA', start='2010-01-01', end='2023-12-31')
tesla_data.reset_index(inplace=True)

# Create make_graph function
def make_graph(stock_data, title):
    plt.figure(figsize=(10, 6))
    plt.plot(stock_data['Date'], stock_data['Close'])
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Close Price USD')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Use make_graph function
make_graph(tesla_data, 'Tesla Historical Stock Prices')
print("Graph displayed!")
