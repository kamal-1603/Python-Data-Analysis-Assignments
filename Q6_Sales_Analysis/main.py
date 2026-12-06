
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "Price": float(price)
    })

df = pd.DataFrame(records)

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Price"]

# Calculate total revenue
total_revenue = df["Revenue"].sum()

# Calculate product-wise revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Find highest revenue product
highest_revenue = product_revenue.max()
top_product = sorted(
    product_revenue[product_revenue == highest_revenue].index
)[0]

# Calculate category-wise revenue
category_summary = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_index()
    .reset_index()
)

# Display results
print(f"Total Revenue: {total_revenue:.2f}")
print(f"Top Product: {top_product} ({highest_revenue:.2f})")
print("Category-wise Revenue:")

for _, row in category_summary.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

# Save category report
category_summary.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=category_summary, x="Category", y="Revenue")

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig("category_sales.png")
plt.close()
