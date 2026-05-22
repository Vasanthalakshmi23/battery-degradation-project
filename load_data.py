import pandas as pd

# Load dataset
df = pd.read_csv("battery_degradation_large_dataset.csv")

# Show first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Show dataset size
print("\nDATASET SIZE:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Show column names
print("\nCOLUMNS:")
print(df.columns)
