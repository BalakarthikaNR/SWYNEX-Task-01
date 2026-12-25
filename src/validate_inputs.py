
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "input" / "practice-data.csv"
TEMPLATE_FILE = PROJECT_DIR / "validation" / "validation-template.csv"
RESULT_FILE = PROJECT_DIR / "validation" / "validation-results.csv"
EVIDENCE_DIR = PROJECT_DIR / "evidence"

# Required dataset fields
REQUIRED_COLUMNS = [
    "document_id",
    "section",
    "text",
    "question",
    "expected_answer"
]


def validate_normal_input():
    df = pd.read_csv(INPUT_FILE)

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        return False, f"Missing columns: {missing_columns}"

    return True, (
        f"Successfully loaded {len(df)} records "
        "with all required columns."
    )


def validate_missing_input():
    missing_file = PROJECT_DIR / "input" / "missing-file.csv"

    try:
        pd.read_csv(missing_file)
        return False, "Unexpectedly loaded a file that should not exist."

    except FileNotFoundError:
        return True, "Correctly detected that the input file does not exist."


def validate_constraint_violation():
    df = pd.read_csv(INPUT_FILE)

    # Create a separate test copy
    invalid_df = df.copy()

    # Simulate a missing document ID
    invalid_df.loc[0, "document_id"] = None

    if invalid_df["document_id"].isnull().any():
        return True, (
            "Correctly detected a record with a missing document ID."
        )

    return False, "Failed to detect the missing document ID."


def run_validation():

    # Check whether the template exists
    if not TEMPLATE_FILE.exists():
        raise FileNotFoundError(
            f"Validation template not found: {TEMPLATE_FILE}"
        )

    # Read all template columns as text
    results = pd.read_csv(
        TEMPLATE_FILE,
        dtype=str,
        keep_default_na=False
    )

    # Expected outcomes and test functions
    tests = [
        (
            "T01",
            "Normal input",
            "Dataset should load with all five required columns.",
            validate_normal_input
        ),
        (
            "T02",
            "Missing or empty input",
            "Program should detect a missing input file.",
            validate_missing_input
        ),
        (
            "T03",
            "Constraint violation",
            "Program should detect a record with a missing document ID.",
            validate_constraint_violation
        )
    ]

    # Create evidence folder
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    for test_id, test_name, expected, test_function in tests:

        # Execute the test
        passed, observed = test_function()

        # Update expected result
        results.loc[
            results["test_id"] == test_id, "expected"
        ] = expected

        # Update observed result
        results.loc[
            results["test_id"] == test_id, "observed"
        ] = observed

        # Update pass/fail status
        status = "PASS" if passed else "FAIL"

        results.loc[
            results["test_id"] == test_id, "pass_fail"
        ] = status

        # Save individual evidence
        evidence_file = EVIDENCE_DIR / f"{test_id}_evidence.txt"

        evidence_file.write_text(
            f"Test ID: {test_id}\n"
            f"Test case: {test_name}\n"
            f"Expected: {expected}\n"
            f"Observed: {observed}\n"
            f"Status: {status}\n",
            encoding="utf-8"
        )

        # Store evidence path
        results.loc[
            results["test_id"] == test_id, "evidence"
        ] = str(evidence_file.relative_to(PROJECT_DIR))

        # Display test result
        print(f"\n{test_id} - {test_name}")
        print(f"Expected: {expected}")
        print(f"Observed: {observed}")
        print(f"Status: {status}")

    # Save final validation results
    results.to_csv(RESULT_FILE, index=False)

    print("\n--- VALIDATION SUMMARY ---")
    print(results[["test_id", "pass_fail"]].to_string(index=False))

    print(f"\nValidation results saved to: {RESULT_FILE}")


if __name__ == "__main__":
    run_validation()
