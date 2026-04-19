import time
#import pandas as pd
import os

from scripts.load_to_sql import load_to_sql, create_database
from data.raw.generate_dataset import generate_dataset
from scripts.feature_engineering import add_features

total_rows = 0  # track total inserted

while True:
    print("Generating new batch...")

    # Step 1: small batch (better for real-time)
    df = generate_dataset(n=50)

    # Step 2: feature engineering
    df = add_features(df)

    # Step 3: load to SQL
    create_database()
    load_to_sql(df, mode="append")

    total_rows += len(df)

    print(f"Batch loaded. Total rows inserted: {total_rows}\n")
    
    file_path = "data/processed/processed_dataset.csv"

    # check if file exists
    file__exists = os.path.isfile(file_path)

    df.to_csv(file_path, mode = "a", index=False, header = not file__exists)
    
    # ✅ Proper stopping condition
    if total_rows >= 200:
        print("Reached 200 records - stopping simulation.\n\n")
        break

    time.sleep(10)