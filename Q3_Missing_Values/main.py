
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    records.append({
        "Category": category,
        "Value": value
    })

df = pd.DataFrame(records)

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

category_means = df.groupby("Category")["Value"].transform("mean")

df["Value"] = df["Value"].fillna(category_means)

df.to_csv("cleaned_data.csv", index=False)

print("Missing Values Filled:", missing_count)
print("Category Averages:")

averages = df.groupby("Category")["Value"].mean().sort_index()

for category, average in averages.items():
    print(f"{category}: {average:.2f}")
