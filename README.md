# Customer Churn Prediction & BI Reporting System

A Python-based predictive analytics system that trains a machine learning model to identify customers at risk of churning, segments them by risk level, quantifies revenue at risk, and delivers an automated executive BI report — built to demonstrate advanced Business Analyst and Data Analyst skills.

## Quick Start

```bash
# Install dependencies
pip install pandas numpy scikit-learn openpyxl

# Run the system
python main.py
```

## What It Does

1. Generates 800 realistic customer records (demographics, usage, contract, billing)
2. Preprocesses data — encodes categoricals, scales features
3. Trains a Logistic Regression classifier to predict churn probability
4. Evaluates model with Accuracy, Precision, Recall, F1, ROC-AUC
5. Identifies top churn drivers (feature importance)
6. Segments all customers into High / Medium / Low risk
7. Calculates annual revenue at risk per segment
8. Generates a 5-sheet BI report in Excel
9. Exports the full dataset as CSV for Tableau/Power BI use

## Output Files

| File | Description |
|---|---|
| `Churn_BI_Report.xlsx` | 5-sheet executive BI report |
| `customer_churn_dataset.csv` | Full dataset with predictions — ready for Tableau/Power BI |

## Project Structure

```
project2_churn_prediction_bi/
├── main.py               # Entry point — orchestrates the full pipeline
├── data_pipeline.py      # Data generation, preprocessing, segmentation
├── churn_model.py        # ML model training, evaluation, prediction
├── bi_report.py          # Excel BI report builder
├── README.md
├── OVERVIEW.md
├── CODE_EXPLANATION.md
├── EXECUTION_GUIDE.md
└── PROJECT_DOC.md
```

## Skills Demonstrated

`Machine Learning` `Predictive Analytics` `Python (scikit-learn, Pandas, NumPy)` `Feature Engineering` `Business Impact Quantification` `Automated BI Reporting` `Data Pipeline Design` `Excel Automation`

## Requirements

- Python 3.8+
- `pandas`
- `numpy`
- `scikit-learn`
- `openpyxl`
