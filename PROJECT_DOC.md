# Project Documentation — Customer Churn Prediction & BI Reporting System

## 1. Project Summary

**Project Name:** Customer Churn Prediction & BI Reporting System
**Category:** Predictive Analytics / Machine Learning / Business Intelligence
**Technology Stack:** Python, scikit-learn, Pandas, NumPy, openpyxl
**Duration to Build:** 2–3 days
**Output:** Trained ML model + 5-sheet BI report + CSV export for dashboarding

---

## 2. Business Context

Subscription-based businesses lose 15–25% of their customer base annually to churn. For a company with 800 customers at an average monthly charge of $70, that translates to over $1M in avoidable annual revenue loss.

Traditional BA approaches flag customers after they've already churned. Predictive analytics allows teams to score every active customer with a churn probability, prioritize outreach to the highest-risk segment, and measure the dollar value of proactive retention.

This project automates that workflow — from raw customer data to a ranked action list for the retention team.

---

## 3. Functional Requirements

| Requirement | Implementation |
|---|---|
| Generate realistic customer feature dataset | `generate_customer_data()` — 800 customers, 10 features |
| Encode and scale features for ML | `preprocess()` — LabelEncoder + StandardScaler |
| Train churn prediction model | Logistic Regression via scikit-learn |
| Evaluate model with standard ML metrics | Accuracy, Precision, Recall, F1, ROC AUC |
| Identify top churn drivers | Logistic regression coefficients as feature importance |
| Score all customers with churn probability | `predict_proba()` for continuous risk scores |
| Segment customers by risk tier | High / Medium / Low based on probability thresholds |
| Quantify revenue at risk per segment | `monthly_charge × 12` aggregated by segment |
| Generate executive BI report | 5-sheet Excel report with charts and recommendations |
| Export data for Tableau/Power BI | Full CSV with predictions and segments |

---

## 4. Data Dictionary

| Feature | Type | Description | Churn Relationship |
|---|---|---|---|
| customer_id | ID | Unique customer identifier | — |
| age | Numeric | Customer age in years | Moderate — older customers slightly more stable |
| gender | Categorical | Male / Female | Minimal impact |
| tenure_months | Numeric | Months as a customer | Negative — longer tenure = lower churn |
| contract_type | Categorical | Month-to-Month / One Year / Two Year | Strong — M2M customers churn 3x more |
| internet_service | Categorical | Fiber Optic / DSL / No Service | Moderate — Fiber customers more likely to switch |
| payment_method | Categorical | Credit Card / Bank Transfer / E-Check / Mail | Minor — E-Check correlates with higher churn |
| monthly_charge | Numeric | Monthly billing amount ($) | Moderate — higher charges increase churn risk |
| num_products | Numeric | Number of subscribed products | Negative — more products = more sticky |
| support_tickets_6mo | Numeric | Support contacts in last 6 months | Positive — high tickets signal dissatisfaction |
| days_since_last_login | Numeric | Recency of platform engagement | Positive — disengagement predicts churn |
| churned | Binary | 1 = churned, 0 = retained (label) | — |

---

## 5. Model Documentation

### Algorithm: Logistic Regression

**Why chosen:**
- Outputs probabilities (0–1), not just binary labels
- Coefficients are directly interpretable as feature importance
- Fast training, no hyperparameter tuning needed for baseline
- Explainable to business stakeholders — a key requirement in BA contexts

**Training Configuration:**
```
train/test split : 75% / 25% (stratified)
regularization  : L2 (default), C=1.0
solver          : lbfgs (default)
max iterations  : 1000
random state    : 42
```

### Churn Drivers (by Feature Importance)

The model learns that these factors most strongly predict churn:

1. **Contract Type** — Month-to-Month customers have the highest churn probability. Migrating them to annual contracts is the single highest-ROI retention action.
2. **Tenure** — Long-term customers are significantly less likely to churn. Early-tenure customers (0–12 months) are the highest-risk window.
3. **Support Tickets** — Each additional support ticket in the last 6 months increases churn probability. Resolving tickets faster is a retention lever.
4. **Days Since Last Login** — Disengagement is a leading indicator. Customers inactive for 90+ days should receive re-engagement campaigns.
5. **Number of Products** — Each additional product increases switching costs and reduces churn risk. Cross-selling is a retention strategy, not just a revenue one.

### Risk Segmentation Thresholds

| Segment | Probability Range | Recommended Action |
|---|---|---|
| High Risk | ≥ 70% | Immediate personal outreach — offer discount or contract upgrade |
| Medium Risk | 40–69% | Automated email campaign — highlight product value and loyalty perks |
| Low Risk | < 40% | Routine engagement — standard communications |

---

## 6. Pipeline Architecture

```
[generate_customer_data()]
        ↓
   800 customer records
        ↓
[preprocess()]
   ↓ LabelEncoder (categoricals)
   ↓ StandardScaler (numerics)
   ↓ train_test_split (75/25 stratified)
        ↓
[train_model()]
   → Logistic Regression fitted
        ↓
[evaluate_model()]
   → Accuracy / Precision / Recall / F1 / AUC
        ↓
[get_feature_importance()]
   → Ranked coefficient table
        ↓
[predict_churn_probabilities()]
   → churn_probability (0–1) for all 800 customers
        ↓
[segment_customers()]
   → High / Medium / Low Risk labels
        ↓
[business_impact()]
   → Revenue at risk per segment
        ↓
[generate_bi_report()] ──→ Churn_BI_Report.xlsx
        ↓
[CSV Export]           ──→ customer_churn_dataset.csv
```

---

## 7. Business Impact Calculations

| Metric | Formula |
|---|---|
| Annual Revenue at Risk | SUM(monthly_charge × 12) for High + Medium Risk customers |
| Churn Rate % | predicted_churners / total_customers × 100 |
| Avg Deal Size at Risk | mean(monthly_charge) for predicted churners |
| Retention ROI | (Revenue at Risk) × (Retention Success Rate %) − Campaign Cost |

---

## 8. Limitations and Future Improvements

| Limitation | Suggested Improvement |
|---|---|
| Synthetic data | Connect to real CRM (Salesforce, HubSpot) or data warehouse |
| Static model | Add model retraining pipeline that runs weekly |
| Single algorithm | Compare Random Forest or XGBoost for higher accuracy |
| No A/B testing framework | Add holdout group to measure retention campaign effectiveness |
| No web interface | Deploy as a Streamlit app for non-technical business users |
| No email alerts | Auto-email the High Risk list to the retention team daily |

---

## 9. Skills This Project Demonstrates

| Skill | Evidence in Project |
|---|---|
| Machine Learning | Logistic Regression training, evaluation, feature importance |
| Predictive Analytics | Churn probability scoring, risk segmentation |
| Python (scikit-learn) | train_test_split, LogisticRegression, StandardScaler, metrics |
| Python (Pandas/NumPy) | Feature engineering, aggregations, data transformations |
| Feature Engineering | LabelEncoder, StandardScaler, derived churn probability logic |
| Business Impact Analysis | Revenue at risk quantification by risk tier |
| BI Report Automation | 5-sheet Excel report with charts, color coding, recommendations |
| Data Pipeline Design | Modular, end-to-end pipeline with clear separation of concerns |
| Stakeholder Communication | Executive Dashboard with plain-English recommendations |
| Tableau/Power BI Readiness | CSV export with all features, predictions, and segments |

---

## 10. How to Present This in Interviews

**What to say:**
> "I built a customer churn prediction system in Python that uses machine learning to identify at-risk customers before they leave. The pipeline generates features from customer behavioral and contract data, trains a Logistic Regression classifier, evaluates it using standard classification metrics, segments customers into High/Medium/Low risk tiers, and calculates the annual revenue at risk per segment. It delivers the results in an automated Excel BI report with actionable retention recommendations and exports a CSV for Tableau/Power BI integration."

**What to highlight:**
- You understand why a probability score is more useful than a binary prediction
- You can translate model output (coefficients) into business recommendations
- You quantified the dollar impact — not just the accuracy — making the project business-relevant
- The CSV export shows you know how BI tools fit into the analytics workflow
- The modular code structure is production-ready, not a Jupyter notebook experiment
