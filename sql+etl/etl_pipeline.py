# ETL Data Pipelin for Retail Sales Analysis using Python and SQL (SQLite)
# Author: [Tanisha Thakur]


import pandas as pd
import sqlite3


print("🔄 Extracting data from CSV...")

data = pd.read_csv("retail_sales.csv")

print(f"✅ Loaded {len(data)} rows from retail_sales.csv\n")

print("🔄 Transforming data...")

data.dropna(inplace=True)

data = data[data['order_date'].notnull()]
data['total_sales'] = data['quantity'] *data['price']

print("✅ Data cleaned and transformed successfully. \n")

print("🔄 Loading data into SQLite database... ")

conn = sqlite3.connect("retail.db")

data.to_sql("sales_data", conn, if_exists="replace", index=False)

print("✅ Data loaded into 'sales_data' table in retail.db.\n")

print("🔄 Running SQL queries to analyze data...\n")

cursor = conn.cursor()

# 1️⃣ Top 5 best-selling products
query1 = """
SELECT product_name, SUM(quantity) AS total_sold
FROM sales_data
GROUP BY product_name
ORDER BY total_sold DESC
LIMIT 5;
"""
print("Top 5 Best-Selling Products:")
for row in cursor.execute(query1):
    print(row)
print()

# 2️⃣ Monthly revenue trend
query2 = """
SELECT strftime('%Y-%m', order_date) AS month, SUM(total_sales) AS monthly_revenue
FROM sales_data
GROUP BY month
ORDER BY month;
"""
print("Monthly Revenue Trend:")
for row in cursor.execute(query2):
    print(row)
print()

# 3️⃣ Highest revenue by region
query3 = """
SELECT region, SUM(total_sales) AS revenue
FROM sales_data
GROUP BY region
ORDER BY revenue DESC
LIMIT 1;
"""
print("Highest Revenue Region:")
for row in cursor.execute(query3):
    print(row)
print()

# =============================
# 6. Close Connection
# =============================
conn.close()
print("🏁 ETL pipeline executed successfully! Database and results ready.") 