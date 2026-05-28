# HR Analytics Project

An end-to-end HR analytics portfolio project that combines data cleaning, exploratory data analysis, attrition prediction, SQL workspace setup, and Power BI reporting.

The project uses the public-style `HRDataset_v14.csv` employee dataset to analyze workforce patterns such as attrition, salary distribution, employee satisfaction, absences, department-level trends, and attrition risk.

## Project Objectives

- Clean HR source data and standardize date columns for analytics and database use.
- Explore attrition patterns across salary, department, position, absences, and employee engagement metrics.
- Train a machine learning model to estimate employee attrition probability.
- Export model-ready outputs for dashboarding and further business analysis.
- Support visualization/reporting in Power BI and SQL-based exploration.

## Project Structure

```text
Hr_Analytics_Project/
|-- Data/
|   `-- raw/
|       |-- HRDataset_v14.csv
|       `-- HRDataset_cleaned.csv
|-- Python/
|   |-- clean.py
|   |-- main.py
|   |-- EDA.ipynb
|   |-- predictive_model.ipynb
|   |-- outputs/
|   |   |-- attrition_prediction.csv
|   |   `-- feature_importance.csv
|   `-- run_outputs/
|       |-- EDA.executed.ipynb
|       `-- predictive_model.executed.ipynb
|-- Power_BI/
|   |-- Dashboard.pbix
|   `-- Health_care.pbix
|-- SQL/
|   `-- .idea/
|-- requirements.txt
`-- README.md
```

## Dataset

Primary input:

- `Data/raw/HRDataset_v14.csv`

Cleaned output:

- `Data/raw/HRDataset_cleaned.csv`

The cleaning script standardizes these date fields to `YYYY-MM-DD`:

- `DOB`
- `DateofHire`
- `DateofTermination`
- `LastPerformanceReview_Date`

It also corrects future DOB values caused by two-digit year parsing, so employee birth dates remain realistic.

## Python Workflow

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run data preparation

```bash
python Python/main.py
```

This regenerates:

```text
Data/raw/HRDataset_cleaned.csv
```

### 4. Run notebooks

Open and run these notebooks in Jupyter, VS Code, PyCharm, or DataSpell:

```text
Python/EDA.ipynb
Python/predictive_model.ipynb
```

The predictive model notebook exports:

```text
Python/outputs/feature_importance.csv
Python/outputs/attrition_prediction.csv
```

## Exploratory Analysis

The EDA notebook reviews:

- Attrition distribution
- Salary vs attrition
- Absences vs attrition
- Department-wise attrition
- Key workforce patterns and business insights

## Predictive Modeling

The predictive model notebook trains a `RandomForestClassifier` using:

- `Salary`
- `EngagementSurvey`
- `EmpSatisfaction`
- `SpecialProjectsCount`
- `Absences`
- `DaysLateLast30`

Model outputs include:

- Feature importance ranking
- Employee-level attrition probability
- Classification report and confusion matrix

## Power BI

Power BI reports are stored in:

```text
Power_BI/
```

These files can be opened with Microsoft Power BI Desktop and connected to the cleaned CSV and exported model outputs.

## SQL

The `SQL/` folder contains the database IDE workspace configuration for MySQL-oriented exploration. The cleaned CSV is formatted with SQL-friendly dates, making it easier to load into a relational database.

## Verified Run Status

The project was successfully validated with:

```bash
python Python/main.py
python -m compileall Python
python -m nbconvert --execute Python/EDA.ipynb
python -m nbconvert --execute Python/predictive_model.ipynb
```

Current generated output shapes:

- Cleaned dataset: `311 rows x 36 columns`
- Attrition prediction output: `311 rows x 5 columns`
- Feature importance output: `6 rows x 2 columns`

## Notes

- Original notebooks may contain local absolute paths from development. If moving this project to another machine, update notebook paths or use project-relative paths.
- The `Python/run_outputs/` folder contains executed notebook copies used for validation.
- Power BI `.pbix` files require Power BI Desktop to open.
