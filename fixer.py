import pandas as pd

# Load customer CSV
df = pd.read_csv("customer_orders.csv", on_bad_lines='skip')

# Show initial dtypes
print("Initial Data Types:")
print(df.dtypes)

# Convert 'amount' (Price) to float, removing $ symbol
df['amount'] = df['amount'].astype(str).str.replace('$', '', regex=True)
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')  # Converts empty strings to NaN

# Convert 'date' column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Show new dtypes
print("\nData Types After Conversion:")
print(df.dtypes)

# Optional: show cleaned data
print("\nCleaned Data:")
print(df)
