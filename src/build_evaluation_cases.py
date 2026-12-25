
from pathlib import Path
import pandas as pd


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "input" / "practice-data.csv"
OUTPUT_FILE = PROJECT_ROOT / "output" / "evaluation_cases.csv"


# Required source columns
REQUIRED_COLUMNS = [
    "document_id",
    "section",
    "question",
    "expected_answer"
]


def build_evaluation_cases():
    # Check whether the input file exists
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    # Load the original dataset
    data = pd.read_csv(
        INPUT_FILE,
        dtype=str,
        keep_default_na=False
    )

    # Validate required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Check for missing required values
    for column in REQUIRED_COLUMNS:
        data[column] = data[column].str.strip()

    missing_values = data[REQUIRED_COLUMNS].eq("").sum()

    if missing_values.any():
        raise ValueError(
            "Missing values detected:\n"
            f"{missing_values[missing_values > 0]}"
        )

    # Create a separate evaluation dataset
    evaluation_cases = data[REQUIRED_COLUMNS].copy()

    # Add unique evaluation case IDs
    evaluation_cases.insert(
        0,
        "evaluation_id",
        [
            f"EVAL-{number:03d}"
            for number in range(1, len(evaluation_cases) + 1)
        ]
    )

    # Create output directory if necessary
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save evaluation cases
    evaluation_cases.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # Display summary
    print("\n--- EVALUATION DATASET SUMMARY ---")
    print(f"Total evaluation cases: {len(evaluation_cases)}")
    print(
        "Unique evaluation IDs:",
        evaluation_cases["evaluation_id"].nunique()
    )
    print(
        "Unique source document IDs:",
        evaluation_cases["document_id"].nunique()
    )

    print("\nEvaluation cases by section:")
    print(evaluation_cases["section"].value_counts())

    print("\nFirst 5 evaluation cases:")
    print(evaluation_cases.head().to_string(index=False))

    print(f"\nEvaluation dataset saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    build_evaluation_cases()
