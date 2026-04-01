# =========================================
# Global Trade Visualization - Complete Code
# =========================================

# Step 1: Install Required Libraries
# !pip install pandas plotly

# Step 2: Import Libraries
import pandas as pd
import plotly.express as px

# Step 3: Load Dataset
url = "https://raw.githubusercontent.com/datasets/trade/master/data/trade.csv"
trade = pd.read_csv(url)

# Step 4: Data Cleaning
trade["Year"] = trade["Year"].astype(int)
trade = trade.dropna()

# Step 5: Filter Latest Year Data
latest_year = trade["Year"].max()
latest_data = trade[trade["Year"] == latest_year]

# Step 6: Top 10 Exporting Countries
top_export = latest_data.sort_values("Export", ascending=False).head(10)
fig = px.bar(
    top_export,
    x="Country",
    y="Export",
    title="Top 10 Exporting Countries"
)
fig.show()

# Step 7: Top 10 Importing Countries
top_import = latest_data.sort_values("Import", ascending=False).head(10)
fig = px.bar(
    top_import,
    x="Country",
    y="Import",
    title="Top 10 Importing Countries"
)
fig.show()

# Step 8: Trade Balance Analysis
latest_data["Trade Balance"] = latest_data["Export"] - latest_data["Import"]
top_balance = latest_data.sort_values("Trade Balance", ascending=False).head(10)
fig = px.bar(
    top_balance,
    x="Country",
    y="Trade Balance",
    title="Top Countries with Positive Trade Balance"
)
fig.show()

# Step 9: Global Trade Map
fig = px.choropleth(
    latest_data,
    locations="Country",
    locationmode="country names",
    color="Export",
    hover_name="Country",
    color_continuous_scale="Blues",
    title="Global Export Distribution"
)
fig.show()

# Step 10: Trade Trend for a Country (India Example)
country = "India"
country_data = trade[trade["Country"] == country]

fig = px.line(
    country_data,
    x="Year",
    y="Export",
    title="Export Trend of India"
)
fig.show()