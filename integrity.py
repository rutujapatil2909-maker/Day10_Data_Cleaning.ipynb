import pandas as pd

# Load CSV from same folder as script
df = pd.read_csv("customer_orders.csv", on_bad_lines='skip')

print(df.head())
print("Shape:", df.shape)
