# -*- coding: utf-8 -*-
"""
Created on Tue Mar 31 13:12:10 2026

@author: admin
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================
# STEP 0: CHECK DIRECTORY
# =========================
print("Current Working Directory:", os.getcwd())

# =========================
# STEP 1: LOAD DATA
# =========================

# If files are in same folder → use this
stock = pd.read_csv("nifty50_data.csv")
disaster = pd.read_csv("nasa_disaster_data.csv")

# If error comes, use full path instead:
# stock = pd.read_csv("C:/Users/admin/Desktop/nifty50_data.csv")
# disaster = pd.read_csv("C:/Users/admin/Desktop/nasa_disaster_data.csv")

# Convert Date columns
stock["Date"] = pd.to_datetime(stock["Date"])
disaster["Date"] = pd.to_datetime(disaster["Date"])

# 🔥 FIX timezone issue
disaster["Date"] = disaster["Date"].dt.tz_localize(None)

# =========================
# STEP 2: CALCULATE RETURNS & VOLATILITY
# =========================

stock["Return"] = stock["Close"].pct_change()
stock["Volatility"] = stock["Return"].rolling(window=5).std()

# =========================
# STEP 3: FILTER DISASTER DATA
# =========================

disaster = disaster[
    (disaster["Date"] >= stock["Date"].min()) &
    (disaster["Date"] <= stock["Date"].max())
]

# =========================
# STEP 4: MERGE DATA
# =========================

merged = pd.merge(stock, disaster, on="Date", how="inner")

print("\nMerged Data:")
print(merged[["Date", "Event", "Type", "Close", "Volatility"]])

# =========================
# STEP 5: VISUALIZATION
# =========================

plt.figure(figsize=(12,6))

# Plot stock price
plt.plot(stock["Date"], stock["Close"], label="Nifty 50")

# Plot disaster points
plt.scatter(merged["Date"], merged["Close"], color="red", label="Disaster Events")

plt.title("Stock Market Volatility During Natural Disasters")
plt.xlabel("Date")
plt.ylabel("Index Value")
plt.legend()
plt.grid()

plt.show()

# =========================
# STEP 6: SAVE OUTPUT
# =========================

merged.to_csv("merged_data.csv", index=False)

print("\n✅ merged_data.csv created successfully")