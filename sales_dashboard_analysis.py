import pandas as pd

df = pd.read_excel("sales_data.xlsx")

# Clean data
df = df.drop_duplicates()

# Create pivot table summary
summary = df.pivot_table(values="sales", index="region", columns="category", aggfunc="sum", fill_value=0)
summary.to_excel("sales_summary.xlsx")

print("Summary exported to sales_summary.xlsx")
