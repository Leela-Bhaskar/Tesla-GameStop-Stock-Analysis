import pandas as pd

print("=== QUESTION 4: GameStop Revenue Data Web Scraping ===")

try:
    print("Getting GameStop revenue data...")
    
    # URL for GameStop revenue data
    url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
    
    # Read HTML tables from the webpage
    tables = pd.read_html(url)
    
    # GameStop data should be in one of the tables
    gme_revenue = tables[1]  # GameStop is usually the second table
    
    # Set column names
    gme_revenue.columns = ['Date', 'Revenue']
    
    # Clean the revenue column (remove $ and commas)
    gme_revenue['Revenue'] = gme_revenue['Revenue'].str.replace(',|\$', '', regex=True)
    
    # Remove empty rows
    gme_revenue = gme_revenue[gme_revenue['Revenue'] != '']
    gme_revenue = gme_revenue.dropna(subset=['Revenue'])
    
    print("Success! GameStop revenue data loaded.")
    
    # Display last 5 rows (REQUIRED by assignment)
    print("\nLast 5 rows of gme_revenue dataframe:")
    print(gme_revenue.tail())
    
except Exception as e:
    print(f"Web scraping failed: {e}")
    print("Using sample GameStop revenue data instead...")
    
    # Sample GameStop revenue data
    gme_revenue = pd.DataFrame({
        'Date': ['2021', '2020', '2019', '2018', '2017', '2016', '2015', '2014', '2013', '2012'],
        'Revenue': ['6011', '5090', '8285', '8547', '9224', '9364', '9296', '9040', '8887', '8886']
    })
    
    print
