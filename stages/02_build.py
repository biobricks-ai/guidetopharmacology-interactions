import pandas as pd
import os

input_path = "download/interactions.csv"
output_path = "brick/data.parquet"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Reading {input_path}...")
# Skip the first row (comment)
try:
    df = pd.read_csv(input_path, skiprows=1, low_memory=False)
except Exception as e:
    print(f"Error reading CSV: {e}")
    raise e

print("Columns found:", df.columns.tolist())

# Clean column names (strip quotes/spaces if any, though read_csv handles quotes)
df.columns = df.columns.str.strip()

# Convert object columns to string
for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].astype(str)

# Ensure numeric columns are numeric where appropriate
numeric_cols = ['Affinity High', 'Affinity Median', 'Affinity Low', 
                'Original Affinity Low nm', 'Original Affinity Median nm', 'Original Affinity High nm']

for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

print(f"Writing to {output_path}...")
df.to_parquet(output_path, compression='snappy')

print("Build complete.")
