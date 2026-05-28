from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "Data" / "raw" / "HRDataset_v14.csv"
CLEANED_DATA_PATH = PROJECT_ROOT / "Data" / "raw" / "HRDataset_cleaned.csv"

DATE_FORMATS = {
    "DOB": "%m/%d/%y",
    "DateofHire": "%m/%d/%Y",
    "DateofTermination": "%m/%d/%Y",
    "LastPerformanceReview_Date": "%m/%d/%Y",
}


def clean_dates() -> Path:
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(f"Raw data file not found: {RAW_DATA_PATH}")

    df = pd.read_csv(RAW_DATA_PATH)

    missing_columns = [col for col in DATE_FORMATS if col not in df.columns]
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise KeyError(f"Missing expected date column(s): {missing}")

    today = pd.Timestamp.today().normalize()

    for column, date_format in DATE_FORMATS.items():
        parsed_dates = pd.to_datetime(
            df[column],
            format=date_format,
            errors="coerce",
        )

        if column == "DOB":
            parsed_dates = parsed_dates.mask(
                parsed_dates > today,
                parsed_dates - pd.DateOffset(years=100),
            )

        df[column] = parsed_dates.dt.strftime("%Y-%m-%d")

    df = df.where(pd.notnull(df), None)
    df.to_csv(CLEANED_DATA_PATH, index=False)
    return CLEANED_DATA_PATH


if __name__ == "__main__":
    output_path = clean_dates()
    print(f"Dates cleaned and file saved: {output_path}")
