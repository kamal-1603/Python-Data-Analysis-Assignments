
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

records = []

for i in range(n):
    label, sales = input().split()

    records.append({
        "Label": label,
        "Sales": float(sales)
    })

df = pd.DataFrame(records)

# Total sales
total = df["Sales"].sum()

# Highest sales (first record in case of tie)
max_index = df["Sales"].idxmax()
highest_label = df.loc[max_index, "Label"]
highest_sales = df.loc[max_index, "Sales"]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(
    x=list(range(n)),
    y=df["Sales"].tolist()
)
plt.xticks(range(n), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
