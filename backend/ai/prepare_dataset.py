import pandas as pd
import os

# -----------------------------
# 1. Project Base Path
# -----------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

RAW_DATASET_DIR = os.path.join(BASE_DIR, "dataset", "raw")
PROCESSED_DATASET_DIR = os.path.join(BASE_DIR, "dataset", "processed")

# Create processed folder if not exists
os.makedirs(PROCESSED_DATASET_DIR, exist_ok=True)

# -----------------------------
# 2. Helper function
# -----------------------------
def load_and_label(folder_name, severity_label):
    """
    Load train, dev, test CSVs from one category folder,
    keep only Category == 1 rows,
    assign severity label.
    """
    all_files = ["train.csv", "dev.csv", "test.csv"]
    dataframes = []

    for file in all_files:
        file_path = os.path.join(RAW_DATASET_DIR, folder_name, file)
        df = pd.read_csv(file_path)

        # Keep only positive examples
        df = df[df["Category"] == 1].copy()

        # Keep only Description column
        df = df[["Description"]]

        # Add severity label
        df["Severity"] = severity_label

        dataframes.append(df)

    return pd.concat(dataframes, ignore_index=True)

# -----------------------------
# 3. Load all categories
# -----------------------------
commenting_df = load_and_label("commenting", "Low")
ogling_df = load_and_label("ogling", "Medium")
groping_df = load_and_label("groping", "High")

# -----------------------------
# 4. Combine into final dataset
# -----------------------------
final_df = pd.concat([commenting_df, ogling_df, groping_df], ignore_index=True)

# Remove empty rows if any
final_df.dropna(subset=["Description"], inplace=True)

# Remove duplicate complaints
final_df.drop_duplicates(subset=["Description"], inplace=True)

# Shuffle dataset
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)

# -----------------------------
# 5. Save final dataset
# -----------------------------
output_path = os.path.join(PROCESSED_DATASET_DIR, "severity_dataset.csv")
final_df.to_csv(output_path, index=False)

# -----------------------------
# 6. Print summary
# -----------------------------
print("✅ Severity dataset created successfully!")
print(f"Saved to: {output_path}")

print("\n📊 Final Dataset Shape:")
print(final_df.shape)

print("\n📌 Severity Distribution:")
print(final_df["Severity"].value_counts())

print("\n📝 First 5 rows:")
print(final_df.head())