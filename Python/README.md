# HR Analytics Python Workflow

This folder contains the Python portion of the HR Analytics Project, including data cleaning, exploratory analysis, attrition modeling, and exported model outputs.

For the full project overview, see the root `README.md`.

## Files

```text
Python/
|-- clean.py
|-- main.py
|-- EDA.ipynb
|-- predictive_model.ipynb
|-- outputs/
|   |-- attrition_prediction.csv
|   `-- feature_importance.csv
`-- run_outputs/
    |-- EDA.executed.ipynb
    `-- predictive_model.executed.ipynb
```

## Setup

From the project root:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run Data Cleaning

```bash
python Python/main.py
```

This reads:

```text
Data/raw/HRDataset_v14.csv
```

And writes:

```text
Data/raw/HRDataset_cleaned.csv
```

## Notebooks

- `EDA.ipynb`: explores attrition, salary, absences, and department-level HR trends.
- `predictive_model.ipynb`: trains a random forest attrition model and exports prediction outputs.

## Model Outputs

```text
Python/outputs/feature_importance.csv
Python/outputs/attrition_prediction.csv
```

These files can be used in Power BI, SQL analysis, or additional reporting.
