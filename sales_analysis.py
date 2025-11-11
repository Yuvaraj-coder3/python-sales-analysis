import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
df = pd.read_csv("sales.csv")

# Add total column
df["Total"] = df["Quantity"] * df["Price"]

print("Full Data:")
print(df)

# Total revenue
total_revenue = df["Total"].sum()
print("\nTotal Revenue:", total_revenue)

# Revenue by product
product_sales = df.groupby("Product")["Total"].sum()
print("\nRevenue by Product:")
print(product_sales)

# Plot
product_sales.plot(kind="bar")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.savefig("revenue_chart.png")   # Save graph as image
plt.show()
