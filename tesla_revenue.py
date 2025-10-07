import pandas as pd
import requests
from bs4 import BeautifulSoup

# Tesla revenue web scraping (use the course URL)
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"

# Read HTML tables from the webpage
tesla_revenue = pd.read_html(url, match="Tesla", flavor='bs4')[0]

# Clean the data (remove $ and commas)
tesla_revenue.columns = ['Date', 'Revenue']
tesla_revenue['Revenue'] = tesla_revenue['Revenue'].str.replace(',|\$',"", regex=True)

# Remove empty strings and replace with NaN
tesla_revenue.loc[tesla_revenue['Revenue'] == "", 'Revenue'] = None
tesla_revenue = tesla_revenue.dropna(subset=['Revenue'])

# Display last 5 rows (REQUIRED by assignment)
print("Last 5 rows of tesla_revenue dataframe:")
print(tesla_revenue.tail())
