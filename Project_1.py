import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("ecommerce_sales_data.csv")

# Convert 'Order_Date' to datetime objects and extract the month
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['month'] = df['Order_Date'].dt.strftime('%b')

month_order = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

total_orders = len(df)
total_sales = df["Sales"].sum()
average_order = df["Sales"].mean()

monthly_sales = (df.groupby("month")["Sales"]
                  .sum()
                  .reindex(month_order))

category_sales = (df.groupby("Category")["Sales"]
                   .sum()
                   .sort_values(ascending=False))

top_products = (df.groupby("Product")["Sales"]
                 .sum()
                 .sort_values(ascending=False)
                 .head(10))

city_sales = (df.groupby("City")["Sales"]
              .sum()
              .sort_values(ascending=False))

payment_methods = df["Payment"].value_counts()

plt.figure(figsize=(18, 10))
plt.suptitle("e-commerce sales dashboard", fontsize=22, fontweight="bold")

# Summary panel
plt.subplot(2, 3, 1)
plt.axis("off")
plt.text(
    0.05,
    0.70,
    f"total sales\n\n₹{total_sales:,.0f}",
    fontsize=22,
    bbox=dict(facecolor="lightgreen", edgecolor="black")
)
plt.text(
    0.05,
    0.35,
    f"Total Orders: {total_orders}\n\nAverage Order Value:₹{average_order:,.0f}",
    fontsize=13
)

# Monthly sales line chart
plt.subplot(2, 3, 2)
plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=3
)
plt.title("monthly Sales")
plt.xlabel("month")
plt.ylabel("Sales")
plt.xticks(rotation=45)

# Sales by category bar chart
plt.subplot(2, 3, 3)
plt.bar(
    category_sales.index,
    category_sales.values
)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=20)

# Top 10 products horizontal bar chart
plt.subplot(2, 3, 4)
plt.barh(
    top_products.index,
    top_products.values
)
plt.title("top 10 products")
plt.xlabel("Sales")

# Payment method pie chart
plt.subplot(2, 3, 5)
plt.pie(
    payment_methods.values,
    labels=payment_methods.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("payment method distribution")

# Sales by city bar chart
plt.subplot(2, 3, 6)
plt.bar(
    city_sales.index,
    city_sales.values
)
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Text report
print("*" * 50)
print("e-commerce sales report")
print("*" * 50)

print(f"total orders            :{total_orders}")
print(f"total sales             :₹{total_sales:,.0f}")
print(f"average order value     : ₹{average_order:,.2f}")

print("\nhighest selling product")
print(df.groupby("Product")["Sales"].sum().idxmax())

print("\nbest performing category")
print(df.groupby("Category")["Sales"].sum().idxmax())

print("\nbest performing city")
print(df.groupby("City")["Sales"].sum().idxmax())

print("\nmost used payment method")
print(payment_methods.idxmax())
