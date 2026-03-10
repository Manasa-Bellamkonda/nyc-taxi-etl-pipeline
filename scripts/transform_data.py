import pandas as pd
from pathlib import Path

# --- Always start paths from the project root ---
BASE_DIR = Path(__file__).resolve().parent.parent

raw_path = BASE_DIR / "data" / "raw" / "yellow_2025-08.parquet"
processed_path = BASE_DIR / "data" / "processed" / "yellow_2025-08_cleaned.parquet"

print("Reading from:", raw_path)

df = pd.read_parquet(raw_path)

print("File loaded successfully!")
print("Shape:", df.shape)
print("\nSample rows:")
print(df.head())

# 2. Basic cleaning
df = df[df["fare_amount"] >= 0]
df = df[df["trip_distance"] > 0]
df = df.dropna(subset=["tpep_pickup_datetime", "tpep_dropoff_datetime"])

# 3. Derive new helper columns
df["pickup_date"] = pd.to_datetime(df["tpep_pickup_datetime"]).dt.date
df["trip_duration_minutes"] = (
    pd.to_datetime(df["tpep_dropoff_datetime"]) -
    pd.to_datetime(df["tpep_pickup_datetime"])
).dt.total_seconds() / 60

# 4. Ensure processed folder exists
processed_path.parent.mkdir(parents=True, exist_ok=True)

# 5. Save the cleaned data
df.to_parquet(processed_path, index=False)

print(f"Cleaned data saved to {processed_path}")