# Tesla & GameStop Stock & Revenue Analysis

This repository contains Python scripts and notebooks for extracting, processing, and visualizing historical stock and revenue data for Tesla (TSLA) and GameStop (GME). It fulfills a Coursera peer-graded assignment.

## Repository Structure

- `tesla_stock.py`  
  Downloads Tesla stock data via yfinance, resets index, saves to CSV, and displays the first five rows.

- `tesla_revenue.py`  
  Web-scrapes Tesla quarterly revenue data, cleans it, and displays the last five rows.

- `gme_stock.py`  
  Downloads GameStop stock data via yfinance, resets index, saves to CSV, and displays the first five rows.

- `gme_revenue.py`  
  Web-scrapes GameStop quarterly revenue data, cleans it, and displays the last five rows.

- `tesla_graph.py`  
  Defines `make_graph()` and plots Tesla closing prices from 2010–2023.

- `gme_graph.py`  
  Uses `make_graph()` to plot GameStop closing prices, highlighting the 2021 short squeeze.

## How to Run

1. Clone this repository:  
