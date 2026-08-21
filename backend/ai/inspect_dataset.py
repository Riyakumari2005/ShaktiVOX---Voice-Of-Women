import pandas as pd
import os

# Get project root automatically
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

# Correct dataset file path
sample_path = os.path.join(BASE_DIR, "dataset", "raw", "groping", "train.csv")

print("Using file path:", sample_path)

df = pd.read_csv(sample_path)

print("\n=== DATASET CHECK ===")
print("Columns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)