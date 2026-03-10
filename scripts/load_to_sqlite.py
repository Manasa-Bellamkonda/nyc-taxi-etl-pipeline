import pandas as pd
import sqlite3
from pathlib import Path

# Path to the processed Parquet file
BASE_DIR = Path(__file__).resolve().parent.parent
processed_path = BASE_DIR / "processed" / "yellow_2025-08_cleaned.parquet"

# Load dataframe
df = pd.read_parquet(processed_path)
print("✅ Loaded cleaned dataframe with shape:", df.shape)

# Connect to (or create) SQLite DB
db_path = BASE_DIR / "nyc_taxi.db"
conn = sqlite3.connect(db_path)

# Load data into a SQL table
table_name = "yellow_taxi_2025_08"
df.to_sql(table_name, conn, if_exists="replace", index=False)
print(f"✅ Data written to SQLite database {db_path}, table '{table_name}'")

# Simple query example
query = "SELECT passenger_count, AVG(total_amount) AS avg_total FROM yellow_taxi_2025_08 GROUP BY passenger_count LIMIT 5;"
result = pd.read_sql_query(query, conn)
print("\n📊 Average total_amount by passenger count:")
print(result)

conn.close()
