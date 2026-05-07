# Execution Guide — Customer Churn Prediction & BI Reporting System

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

Check your Python version:
```bash
python --version
```

---

## Step 1: Install Dependencies

```bash
pip install pandas numpy scikit-learn openpyxl
```

All four packages are standard and widely used in data science and business analytics roles.

---

## Step 2: Run the Project

```bash
cd project2_churn_prediction_bi
python main.py
```

---

## Expected Console Output

```
============================================================
  CUSTOMER CHURN PREDICTION & BI REPORTING SYSTEM
============================================================

[1/5] Generating customer dataset...
      Customers loaded   : 800
      Actual churners    : XXX (XX.X%)
      Features           : 10 input variables

[2/5] Preprocessing data...
      Features encoded and scaled: 10 features ready

[3/5] Training Logistic Regression model...

      --- MODEL PERFORMANCE ---
      Accuracy   : XX.XX%
      Precision  : XX.XX%
      Recall     : XX.XX%
      F1 Score   : XX.XX%
      ROC AUC    : XX.XX%
      Test set   : 200 customers

[4/5] Generating predictions and business insights...

      --- TOP CHURN DRIVERS ---
      #1 contract_type               → increases churn risk
      #2 tenure_months               → decreases churn risk
      #3 support_tickets_6mo         → increases churn risk
      #4 days_since_last_login       → increases churn risk
      #5 num_products                → decreases churn risk

      --- BUSINESS IMPACT ---
      Predicted churners : XXX (XX.X%)
      High Risk          : XXX customers
      Medium Risk        : XXX customers
      Revenue at Risk    : $XXX,XXX / year

[5/5] Generating BI Report...
      BI Report saved → Churn_BI_Report.xlsx
  Dataset exported    → customer_churn_dataset.csv

============================================================
  PIPELINE COMPLETE
  BI Report  : C:\...\Churn_BI_Report.xlsx
  CSV Export : C:\...\customer_churn_dataset.csv
============================================================
```

---

## Output Files

| File | Description |
|---|---|
| `Churn_BI_Report.xlsx` | 5-sheet formatted BI report |
| `customer_churn_dataset.csv` | Full 800-row dataset with predictions and risk segments |

---

## Excel Report Sheets

Open `Churn_BI_Report.xlsx` in Excel or Google Sheets:

| Sheet | Contents |
|---|---|
| Executive Dashboard | 7 KPI cards + 5 strategic business recommendations |
| Model Performance | Accuracy, AUC, F1, Precision, Recall + Confusion Matrix |
| Feature Importance | Ranked churn drivers + bar chart |
| Risk Segments | High / Medium / Low segment summary stats |
| High Risk Customers | Top 50 highest-risk customer profiles — retention action list |

---

## Using the CSV with Tableau or Power BI

The exported `customer_churn_dataset.csv` contains:
- All original customer features
- `churn_probability` (0.0 – 1.0) — continuous score
- `predicted_churn` (0 or 1) — binary label
- `risk_segment` (High / Medium / Low) — category for dashboard filters

**In Tableau:**
1. Data → Connect → Text File → select `customer_churn_dataset.csv`
2. Drag `risk_segment` to Filters
3. Drag `churn_probability` to Color
4. Build bar charts by `contract_type`, `internet_service`, `tenure_months`

**In Power BI:**
1. Get Data → Text/CSV → select the file
2. Use `risk_segment` as a slicer
3. Create a donut chart with `risk_segment` values
4. Create a scatter plot: X = `tenure_months`, Y = `churn_probability`

---

## Re-Running the Project

Re-running `main.py` generates a fresh dataset and overwrites the output files. Results are consistent because `seed=42` is fixed. To test different scenarios:

```python
# In data_pipeline.py, change:
df_raw = generate_customer_data(n=800, seed=42)
# To a different seed to get a different random dataset:
df_raw = generate_customer_data(n=800, seed=99)
```

---

## Adapting to Real Data

To use real customer data:

1. **Replace `generate_customer_data()`** — load a real CSV or database query instead:
   ```python
   df_raw = pd.read_csv("real_customers.csv")
   ```

2. **Update feature columns** in `preprocess()` — match your actual column names

3. **Keep the model and reporting code as-is** — the pipeline handles any properly formatted DataFrame

4. **Required columns**: The model expects these feature types (rename your columns to match):
   - Numeric: `age`, `tenure_months`, `monthly_charge`, `num_products`, `support_tickets_6mo`, `days_since_last_login`
   - Categorical: `gender`, `contract_type`, `internet_service`, `payment_method`
   - Target label: `churned` (1 = churned, 0 = retained)

---

## Troubleshooting

| Issue | Solution |
|---|---|
| `ModuleNotFoundError: sklearn` | Run `pip install scikit-learn` |
| `ModuleNotFoundError: numpy` | Run `pip install numpy` |
| Report not opening | Ensure Excel or LibreOffice is installed |
| Low model accuracy | Normal for synthetic data — real customer data yields higher accuracy |
| `ConvergenceWarning` | Increase `max_iter` in `LogisticRegression()` (already set to 1000) |
