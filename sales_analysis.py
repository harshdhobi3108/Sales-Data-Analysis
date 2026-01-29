import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Data cleaning
df.fillna(df.mean(numeric_only=True), inplace=True)
df.drop_duplicates(inplace=True)

# Analysis
total_sales = df['Total_Sales'].sum()
average_sales = df['Total_Sales'].mean()
highest_sale = df['Total_Sales'].max()
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Report
print("📊 SALES ANALYSIS REPORT")
print("-" * 30)
print(f"Total Revenue: ₹{total_sales:,.2f}")
print(f"Average Sale Value: ₹{average_sales:,.2f}")
print(f"Highest Single Sale: ₹{highest_sale:,.2f}")
print(f"Best-Selling Product: {best_product}")
