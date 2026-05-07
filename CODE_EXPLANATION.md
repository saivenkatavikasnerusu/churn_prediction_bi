# Code Explanation — Customer Churn Prediction & BI Reporting System

## File Structure Overview

```
main.py           → Orchestrator: runs the full pipeline in order
data_pipeline.py  → Data layer: customer data generation, preprocessing, segmentation
churn_model.py    → ML layer: model training, evaluation, predictions, business impact
bi_report.py      → Report layer: 5-sheet Excel BI report builder
```

---

## data_pipeline.py

### `generate_customer_data(n=800, seed=42)`

Generates a realistic synthetic customer dataset with these features:

| Feature | Type | Range / Values |
|---|---|---|
| age | Integer | 22–65 |
| gender | Categorical | Male / Female |
| tenure_months | Integer | 1–72 months |
| contract_type | Categorical | Month-to-Month, One Year, Two Year |
| internet_service | Categorical | Fiber Optic, DSL, No Service |
| payment_method | Categorical | Credit Card, Bank Transfer, Electronic Check, Mailed Check |
| monthly_charge | Float | $20–$120 |
| num_products | Integer | 1–4 products |
| support_tickets_6mo | Integer | 0–10 tickets |
| days_since_last_login | Integer | 0–180 days |

**Churn label generation — the key logic:**
```python
churn_score = (
    0.40 * (contracts == "Month-to-Month")  # biggest churn driver
    - 0.25 * (tenure / 72)                  # long-term customers stay
    + 0.20 * (support_tickets / 10)         # unhappy customers leave
    + 0.15 * (last_login_days / 180)        # disengaged = likely churner
    - 0.10 * (num_products / 4)             # more products = more sticky
)
```
A **sigmoid function** converts this score into a probability, then a random draw against that probability creates the binary churn label. This produces realistic, non-trivial class imbalance.

`seed=42` ensures reproducible results across runs.

### `preprocess(df)`
- **LabelEncoder** converts string categories to integers (required for scikit-learn)
- **StandardScaler** scales all numeric features to mean=0, std=1 — critical for logistic regression's gradient descent
- Returns: `X_scaled`, `y`, `feature_cols`, `df_encoded`, `scaler`, `encoders`

### `segment_customers(df)`
Applies a simple if/elif logic to the `churn_probability` column:
- ≥ 0.70 → **High Risk**
- 0.40–0.69 → **Medium Risk**
- < 0.40 → **Low Risk**

These thresholds are business-configurable — different industries use different cutoffs.

---

## churn_model.py

### `train_model(X, y)`
Uses `train_test_split` with `stratify=y` to ensure both train and test sets have the same churn-to-non-churn ratio. This is critical for imbalanced datasets.

**`LogisticRegression` key parameters:**
- `max_iter=1000` — sufficient iterations for the solver to converge
- `C=1.0` — regularization strength (higher = less regularization)
- `random_state=42` — reproducibility

### `evaluate_model(model, X_test, y_test)`

Returns five classification metrics:

| Metric | What It Measures | Business Meaning |
|---|---|---|
| Accuracy | % of all predictions correct | Overall model reliability |
| Precision | % of predicted churners who actually churned | Cost of false alarms (unnecessary calls) |
| Recall | % of actual churners the model caught | Cost of missing a real churner |
| F1 Score | Harmonic mean of precision and recall | Balance between both concerns |
| ROC AUC | Model's discrimination power (0.5=random, 1.0=perfect) | How well it ranks customers by churn risk |

**Confusion matrix breakdown:**
- **True Positives (TP)**: Correctly identified churners — retention team can act
- **False Positives (FP)**: Non-churners flagged as churners — wasted retention budget
- **False Negatives (FN)**: Missed churners — revenue lost silently
- **True Negatives (TN)**: Correctly identified retained customers

### `get_feature_importance(model, feature_names)`
`model.coef_[0]` returns the logistic regression coefficients:
- **Positive coefficient** → feature increases churn probability
- **Negative coefficient** → feature decreases churn probability (protective)
- `abs_importance` enables ranking regardless of direction

### `predict_churn_probabilities(model, X, df_original)`
`model.predict_proba(X)[:, 1]` returns the probability of class 1 (churn) for every customer. This continuous score is more useful than a binary yes/no because it enables prioritization.

### `business_impact(df_with_preds)`
Converts model output into a financial metric stakeholders understand:
- **Revenue at Risk** = `monthly_charge × 12` summed for predicted churners
- Separated by segment so leadership can size the financial exposure of each risk tier

---

## bi_report.py

### Style Helpers
Same pattern as Project 1: `_hdr()`, `_border()`, `_auto_width()`, `_write_df()` — generic utilities that keep the report-building code clean.

### `generate_bi_report(metrics, business, feature_df, df_full, output_path)`

**Sheet 1 — Executive Dashboard:**
- 7 KPI cards across the top row (Total Customers, Churners, Churn Rate, Revenue at Risk, High Risk Count, Accuracy, AUC)
- 5 strategic recommendations with specific action items for the retention team
- Designed to be the only sheet a C-suite stakeholder needs to read

**Sheet 2 — Model Performance:**
- 5 classification metrics with plain-English business interpretation
- Confusion matrix showing TP / FP / FN / TN counts
- Color-coded header row for fast scanning

**Sheet 3 — Feature Importance:**
- Ranked table of all features by absolute coefficient value
- Horizontal bar chart visualizing which factors drive churn most
- Business teams use this to design interventions (e.g., "improve support ticket resolution")

**Sheet 4 — Risk Segments:**
- Aggregated stats for High / Medium / Low risk groups
- Average monthly charge, tenure, and churn probability per segment
- Informs how to size retention campaign budgets

**Sheet 5 — High Risk Customer List:**
- Top 50 highest-probability churners with full profiles
- Sorted by `churn_probability` descending — the retention team's action list
- Includes contract type, support tickets, days inactive — context for personalized outreach

---

## main.py

Orchestrates all modules in 5 clearly labeled steps, printing a business-readable console output:
1. Data generation with churn rate summary
2. Preprocessing confirmation
3. Model training and metric display
4. Top 5 churn drivers and business impact
5. Report generation and CSV export

The CSV export (`customer_churn_dataset.csv`) includes churn probabilities and risk segments, making the data immediately loadable into Tableau or Power BI for interactive dashboard development.
