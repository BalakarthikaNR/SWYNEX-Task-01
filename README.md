# SWYNEX Task 1 – Document Inventory and Evaluation Cases

## 1. Project Overview

This project was completed as part of the SWYNEX Technologies Generative AI Internship.

The assignment focuses on preparing fictional practice documents, generating a structured document inventory, creating separate evaluation cases, and validating input data.

The project uses the supplied `practice-data.csv` file. The dataset represents a fictional practice scenario and does not contain real client documents.

**Project objective:** Generate a document inventory, prepare a separate evaluation dataset, validate input handling, record test evidence, and document the original-to-output workflow.

## 2. Tools and Technologies

- Python 3.12
- Pandas
- CSV files
- Visual Studio Code
- PowerShell

## 3. Project Structure

```text
SWYNEX-Task-01/
|
|-- input/
|   |-- practice-data.csv
|   |-- data-dictionary.csv
|   |-- mock-input.json
|
|-- src/
|   |-- build_inventory.py
|   |-- validate_inputs.py
|   |-- build_evaluation_cases.py
|
|-- output/
|   |-- document_inventory.csv
|   |-- evaluation_cases.csv
|
|-- validation/
|   |-- validation-template.csv
|   |-- validation-results.csv
|
|-- evidence/
|   |-- T01_evidence.txt
|   |-- T02_evidence.txt
|   |-- T03_evidence.txt
|   |-- project_structure.png
|   |-- document_inventory.png
|   |-- evaluation_cases.png
|   |-- validation_results.png
|
|-- README.md
|-- .gitignore
```

## 4. Input Dataset

The project uses the supplied `practice-data.csv` dataset.

The original dataset contains 24 fictional records and five fields:

| Field | Description |
|---|---|
| `document_id` | Unique identifier assigned to a document record |
| `section` | Category or section associated with the record |
| `text` | Fictional document content |
| `question` | Evaluation question associated with the document |
| `expected_answer` | Expected response for the evaluation question |

The original input file is preserved separately. Processing is performed using the copy inside the project's `input/` directory.

The supplied question and expected-answer fields are retained to maintain traceability between each evaluation case and its source document.

## 5. Input Assumptions

The following assumptions were used:

- The supplied practice dataset is fictional and intended for local practice.
- The five original column names are treated as required fields.
- Each document record is expected to contain a document ID.
- Missing values are inspected and reported rather than silently replaced.
- The original dataset is not modified during validation.
- The inventory adds a `record_status` field to identify complete or incomplete records.
- Evaluation cases are generated from the existing question and expected-answer fields.
- No real customer information, credentials, or confidential documents are used.

## 6. Document Inventory Generation

The `src/build_inventory.py` script processes the supplied CSV file using Pandas.

The script performs the following operations:

1. Reads the input dataset.
2. Checks whether all five required columns are present.
3. Counts the total number of records.
4. Identifies unique and duplicate document IDs.
5. Checks missing values in each required field.
6. Generates a record-status field.
7. Saves the processed result as `output/document_inventory.csv`.

The generated inventory preserves all five original fields and adds one additional field:

- `record_status`

The record status identifies whether the required fields in a record are complete.

### Inventory Results

| Metric | Result |
|---|---:|
| Total records | 24 |
| Unique document IDs | 24 |
| Duplicate document IDs | 0 |
| Missing document IDs | 0 |
| Missing sections | 0 |
| Missing text values | 0 |
| Missing questions | 0 |
| Missing expected answers | 0 |
| Complete records | 24 |

The records are distributed across three sections:

| Section | Records |
|---|---:|
| Access | 8 |
| Billing | 8 |
| Privacy | 8 |

The generated inventory contains 24 records and six fields.

## 7. Evaluation Case Generation

The `src/build_evaluation_cases.py` script creates a separate evaluation dataset from the supplied input.

It performs the following operations:

1. Reads the original practice dataset.
2. Checks for the required evaluation fields.
3. Checks for missing required values.
4. Retains the document ID, section, question, and expected answer.
5. Generates a unique evaluation ID for every case.
6. Saves the result as `output/evaluation_cases.csv`.

### Evaluation Dataset Results

| Metric | Result |
|---|---:|
| Total evaluation cases | 24 |
| Unique evaluation IDs | 24 |
| Unique source document IDs | 24 |
| Access cases | 8 |
| Billing cases | 8 |
| Privacy cases | 8 |

The evaluation dataset contains five fields:

- `evaluation_id`
- `document_id`
- `section`
- `question`
- `expected_answer`

The original practice dataset remains unchanged. Each evaluation case can be traced to its corresponding source document using `document_id`.

## 8. Validation and Testing

The `src/validate_inputs.py` script performs three validation cases to check input-handling behavior.

The tests use the supplied validation template and record the expected result, observed result, test status, and evidence.

### Test Cases

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Dataset should load with all five required columns. | Successfully loaded 24 records with all required columns. | PASS |
| T02 | Missing input | Program should detect a missing input file. | Correctly detected that the input file does not exist. | PASS |
| T03 | Constraint violation | Program should detect a record with a missing document ID. | Correctly detected a record with a missing document ID. | PASS |

### Validation Summary

- T01 – PASS
- T02 – PASS
- T03 – PASS

The constraint-violation test uses a modified in-memory copy of the dataset. The original input file remains unchanged.

The validation results are saved in:

`validation/validation-results.csv`

Individual test evidence and screenshots are saved in the `evidence/` directory.

## 9. Original-to-Output Workflow

The project follows this processing workflow:

```text
Supplied Fictional Practice Dataset
                 |
                 v
          practice-data.csv
                 |
                 v
           Input Inspection
                 |
        +--------+--------+
        |                 |
        v                 v
build_inventory.py   build_evaluation_cases.py
        |                 |
        v                 v
Document Inventory   Evaluation Cases
        |                 |
        v                 v
document_inventory.csv  evaluation_cases.csv

                 |
                 v
         validate_inputs.py
                 |
                 v
       Three Validation Cases
       T01 - Normal Input
       T02 - Missing Input
       T03 - Constraint Violation
                 |
                 v
    Validation Results and Evidence
```

The original dataset is preserved separately from generated outputs. Processing and validation are performed locally using Python.

## 10. Setup and Execution

### Requirements

- Python 3.12
- Pandas
- Visual Studio Code or another Python editor

### Install Dependencies

Activate the project virtual environment and install Pandas if it is not already available:

```powershell
pip install pandas
```

### Generate the Document Inventory

Run from the project root:

```powershell
python src/build_inventory.py
```

Output:

`output/document_inventory.csv`

### Generate Evaluation Cases

Run:

```powershell
python src/build_evaluation_cases.py
```

Output:

`output/evaluation_cases.csv`

### Run Validation Tests

Run:

```powershell
python src/validate_inputs.py
```

Output:

`validation/validation-results.csv`

Individual evidence files are generated inside:

`evidence/`

## 11. Limitations and Conclusion

### Limitations

- This task focuses on document preparation, inventory generation, evaluation-case preparation, and input validation.
- It does not implement a complete document question-answering application.
- Retrieval, embeddings, vector databases, LLM-based generation, and citation evaluation are outside the scope of this task.
- The constraint-violation test uses an in-memory modified dataset rather than changing the original input.
- The evaluation cases are derived from the supplied question and expected-answer fields; they do not represent results from an actual AI assistant.

### Conclusion

The project generated a structured document inventory and a separate evaluation dataset from the supplied fictional practice data.

The inventory contains 24 complete records, with no duplicate document IDs or missing required values. The evaluation dataset contains 24 uniquely identified cases distributed across Access, Billing, and Privacy sections.

Three validation tests confirmed normal input handling, missing-file detection, and detection of a record with a missing document ID.

The project preserves the original input, records validation evidence, and documents the tools, assumptions, setup, limitations, and processing workflow.

This completes the implementation of the document inventory, evaluation-case preparation, and input-validation components for Task 1.