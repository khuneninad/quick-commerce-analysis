
# Clean ETL Pieline

from data.raw.generate_dataset import generate_dataset
from scripts.feature_engineering import add_features

# Step 1: Generate raw data
df = generate_dataset(n=1000)

# Step 2: Add features
df = add_features(df)

# Step 3: Save processed
df.to_csv("data/processed/processed_dataset.csv",mode="a",index=False)

print("Pipeline complete ✅")