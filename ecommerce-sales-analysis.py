import pandas as pd
import matplotlib.pyplot as plt

sales_data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Product": ["Laptop", "Mobile", "Laptop", "Headphones", "Mobile", "Laptop"],
    "Sales": [50000, 30000, 60000, 15000, 40000, 70000]
}

df = pd.DataFrame(sales_data)

print("E-Commerce Sales Data")
print(df)

top_products = df.groupby("Product")["Sales"].sum()
print("\nTop Selling Products:")
print(top_products)

monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales Trend:")
print(monthly_sales)

top_products.plot(kind="bar")
plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()bv 
