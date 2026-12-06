
import pandas as pd

n = int(input())

records = []

for i in range(n):
    name, marks, attendance = input().split()

    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

print("Eligible Students:")

if eligible.empty:
    print("No Eligible Students")
else:
    for _, row in eligible.iterrows():
        print(
            row["Name"],
            f'{row["Marks"]:g}',
            f'{row["Attendance"]:g}'
        )

print("Total Eligible:", len(eligible))
