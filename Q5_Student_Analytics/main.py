
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append({
        "Name": name,
        "Mark1": int(m1),
        "Mark2": int(m2),
        "Mark3": int(m3),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

# Calculate student averages
df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

# Pass or Fail
df["Result"] = (
    (df[["Mark1", "Mark2", "Mark3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
).map({True: "Pass", False: "Fail"})

# Class average
class_average = df["Average"].mean()

# Topper (first student in case of tie)
topper_index = df["Average"].idxmax()
topper = df.loc[topper_index]

# Pass count
pass_count = (df["Result"] == "Pass").sum()

# Failed students
failed = df[df["Result"] == "Fail"]["Name"].tolist()

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper['Name']} ({topper['Average']:.2f})")
print("Students Passed:", pass_count)

print("Failed Students:")
if failed:
    for name in failed:
        print(name)
else:
    print("None")

# Save CSV report
df.to_csv("student_report.csv", index=False)
