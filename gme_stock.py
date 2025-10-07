import yfinance as yf
import pandas as pd

print("=== QUESTION 3: GameStop (GME) Stock Data ===")

# Step 1: Download GameStop data
print("Downloading GameStop data...")
gme_data = yf.download('GME', start='2010-01-01', end='2023-12-31')
print("Download complete!")

# Step 2: Reset index (REQUIRED by assignment)
gme_data.reset_index(inplace=True)

# Step 3: Save to CSV (REQUIRED by assignment)  
gme_data.to_csv('gme_data.csv', index=False)

# Step 4: Display first 5 rows (REQUIRED by assignment)
print("\nFirst 5 rows of gme_data after reset_index:")
print(gme_data.head())
