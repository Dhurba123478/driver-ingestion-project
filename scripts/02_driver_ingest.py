# Step 1: Import libraries
import pandas as pd
from pathlib import Path

# Step 2: Define paths
RAW_DIR = Path("../data/raw")  # Folder with raw CSV files
PROCESSED_DIR = Path("../data/processed")  # Folder to save combined CSV
OUT_FILE = PROCESSED_DIR / "driver_combined.csv"

# Step 3: Find all CSV files
csv_files = list(RAW_DIR.glob("driver_*.csv"))
print(f"Found {len(csv_files)} CSV files")

# Step 4: Read CSVs and store in a list
dfs = []

for f in csv_files:
    df = pd.read_csv(f)

    # Step 4A: Data cleaning
    df = df.dropna()  # Remove rows with missing values
    df['orders_delivered'] = pd.to_numeric(df['orders_delivered'], errors='coerce')
    df['hours_worked'] = pd.to_numeric(df['hours_worked'], errors='coerce')
    df = df.dropna()  # Remove rows that became NaN after conversion

    # Step 4B: Track source file
    df["source_file"] = f.name

    dfs.append(df)
    print(f"Read {f.name} with {len(df)} rows after cleaning")

# Step 5: Combine all CSVs
if dfs:
    combined_df = pd.concat(dfs, ignore_index=True)
    print(f"Combined DataFrame has {len(combined_df)} rows")
else:
    print("No CSV files found")
    exit()

# Step 6: Save combined CSV
PROCESSED_DIR.mkdir(exist_ok=True)  # Make sure folder exists
combined_df.to_csv(OUT_FILE, index=False)
print(f"Saved combined CSV to {OUT_FILE}")

# Step 7: Simple analytics summary
summary = combined_df.groupby('driver_id')['orders_delivered'].sum().reset_index()
print("\nTotal orders delivered per driver:")
print(summary)