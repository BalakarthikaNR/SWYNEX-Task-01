
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "input" / "practice-data.csv"
OUTPUT_FILE = PROJECT_DIR / "output" / "document_inventory.csv"

# Required dataset fields
REQUIRED_COLUMNS = [
    "document_id",
    "section",
    "text",
    "question",
    "expected_answer"
]


def build_inventory():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    inventory = df[REQUIRED_COLUMNS].copy()

    # Identify complete and incomplete records
    incomplete_rows = df[REQUIRED_COLUMNS].isnull().any(axis=1)
    inventory["record_status"] = "Complete"
    inventory.loc[incomplete_rows, "record_status"] = "Incomplete"

    # Save inventory
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    inventory.to_csv(OUTPUT_FILE, index=False)

    # Display statistics
    print("\n--- DOCUMENT INVENTORY ---")
    print(f"Total records: {len(df)}")
    print(f"Unique document IDs: {df['document_id'].nunique()}")
    print(f"Duplicate document IDs: {df['document_id'].duplicated().sum()}")

    print("\nMissing values:")
    print(df[REQUIRED_COLUMNS].isnull().sum())

    print("\nSection-wise summary:")
    print(df.groupby("section").size().to_string())

    print("\nRecord status:")
    print(inventory["record_status"].value_counts().to_string())

    print(f"\nInventory saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    build_inventory()
