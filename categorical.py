import pandas as pd

# -----------------------------
# STEP 1: Load CSV
# -----------------------------
df = pd.read_csv("customer_orders_v2.csv", on_bad_lines='skip')

# -----------------------------
# STEP 2: Show original info
# -----------------------------
print("Original Shape:", df.shape)
print("\nMissing Values Report:")
print(df.isna().sum())
print("\nOriginal Locations:", df['Location'].unique())

# -----------------------------
# STEP 3: Convert 'amount' to numeric
# -----------------------------
df['amount'] = df['amount'].astype(str).str.replace('$', '', regex=True)
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')  # converts missing values to NaN

# Fill missing numeric values with median
numeric_cols = df.select_dtypes(include=['number']).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

# -----------------------------
# STEP 4: Convert 'date' to datetime
# -----------------------------
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# -----------------------------
# STEP 5: Normalize 'Location'
# -----------------------------
df['Location'] = df['Location'].str.strip().str.title()

# -----------------------------
# STEP 6: Remove duplicate rows
# -----------------------------
df_cleaned = df.drop_duplicates()

# -----------------------------
# STEP 7: Show cleaned info
# -----------------------------
print("\nCleaned Shape:", df_cleaned.shape)
print("Rows Removed:", df.shape[0] - df_cleaned.shape[0])
print("\nNormalized Locations:", df_cleaned['Location'].unique())
print("\nCleaned Data:")
print(df_cleaned)

# -----------------------------
# STEP 8: Save cleaned CSV
# -----------------------------
df_cleaned.to_csv("customer_orders_v2_cleaned.csv", index=False)
print("\nCleaned CSV saved as 'customer_orders_v2_cleaned.csv'")
