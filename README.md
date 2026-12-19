
Enterprise Data Quality & Anomaly Analyzer

An automated Python utility built with Pandas and NumPy to validate enterprise tabular datasets, detect duplicate records, identify missing attributes, and flag statistical outliers before database ingestion.

🎯 Background & Motivation

Drawing from over 11 years of experience managing high-volume government registries and building Oracle database diagnostic tools, this project translates traditional database integrity checks into a fast, scalable Python workflow suitable for modern ETL pipelines and data science preprocessing.

✨ Key Features

• Schema & Completeness Audit: Automatically identifies null/missing values across all dataset columns.
• Deduplication Detection: Flags exact duplicate rows prior to relational database loading.
• Statistical Outlier Detection: Uses NumPy Z-score calculations to detect extreme numerical anomalies (e.g., irregular financial entries).

🛠️ Tech Stack

• Language: Python 3.x
• Libraries: Pandas, NumPy


🚀 Quick Start

1. Clone the repository:
bash
git clone https://github.com/hashimokour/enterprise-data-quality-analyzer.git

2. Install dependencies:
bash
pip install pandas numpy

3. Run the analyzer:
bash
python data_validator.py
