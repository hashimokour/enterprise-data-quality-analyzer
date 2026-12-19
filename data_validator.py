python
import pandas as pd
import numpy as np


def analyze_enterprise_data(df: pd.DataFrame) -> dict:
    """Performs automated data quality checks, anomaly detection, and statistical profiling

    on enterprise tabular datasets.
    """
    report = {
        "total_records": len(df),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values_per_column": df.isnull().sum().to_dict(),
    }

    # Detect numerical outliers using Z-score (NumPy)
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    outliers = {}
    for col in numeric_cols:
        col_data = df[col].dropna()
        if len(col_data) > 0 and col_data.std() != 0:
            z_scores = np.abs((col_data - col_data.mean()) / col_data.std())
            outliers[col] = int((z_scores > 3).sum())

    report["statistical_outliers"] = outliers
    return report


if __name__ == "__main__":
    # Sample simulated corporate transactions dataset
    sample_data = pd.DataFrame({
        "company_id":,
        "capital_jod": [50000, 75000, 62000, 62000, np.nan, 9500000],
        "employees":,
    })

    quality_summary = analyze_enterprise_data(sample_data)
    print("Data Quality & Anomaly Report:")
    for key, value in quality_summary.items():
        print(f"- {key}: {value}")
