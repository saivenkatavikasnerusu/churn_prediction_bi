"""
Customer Churn Prediction & BI Reporting System
-------------------------------------------------
Generates synthetic customer data, trains a Logistic Regression model,
evaluates model performance, segments customers by churn risk, calculates
business impact (revenue at risk), and produces an executive BI report in Excel.
"""

import os
from data_pipeline import generate_customer_data, preprocess, segment_customers
from churn_model import (
    train_model, evaluate_model, get_feature_importance,
    predict_churn_probabilities, business_impact,
)
from bi_report import generate_bi_report


def main():
    print("=" * 60)
    print("  CUSTOMER CHURN PREDICTION & BI REPORTING SYSTEM")
    print("=" * 60)

    output_path = "Churn_BI_Report.xlsx"

    print("\n[1/5] Generating customer dataset...")
    df_raw = generate_customer_data(n=800)
    print(f"      Customers loaded   : {len(df_raw):,}")
    print(f"      Actual churners    : {df_raw['churned'].sum():,} ({df_raw['churned'].mean()*100:.1f}%)")
    print(f"      Features           : {df_raw.shape[1] - 2} input variables")

    print("\n[2/5] Preprocessing data...")
    X_scaled, y, feature_names, df_encoded, scaler, encoders = preprocess(df_raw)
    print(f"      Features encoded and scaled: {len(feature_names)} features ready")

    print("\n[3/5] Training Logistic Regression model...")
    model, X_train, X_test, y_train, y_test = train_model(X_scaled, y)
    metrics = evaluate_model(model, X_test, y_test)

    print("\n      --- MODEL PERFORMANCE ---")
    print(f"      Accuracy   : {metrics['accuracy']}%")
    print(f"      Precision  : {metrics['precision']}%")
    print(f"      Recall     : {metrics['recall']}%")
    print(f"      F1 Score   : {metrics['f1_score']}%")
    print(f"      ROC AUC    : {metrics['roc_auc']}%")
    print(f"      Test set   : {metrics['test_size']} customers")

    print("\n[4/5] Generating predictions and business insights...")
    feature_importance_df = get_feature_importance(model, feature_names)

    print("\n      --- TOP CHURN DRIVERS ---")
    for _, row in feature_importance_df.head(5).iterrows():
        direction = "increases" if row["coefficient"] > 0 else "decreases"
        print(f"      #{int(row['rank'])} {row['feature']:<30} → {direction} churn risk")

    df_predictions = predict_churn_probabilities(model, X_scaled, df_raw)
    df_segmented = segment_customers(df_predictions)

    biz = business_impact(df_segmented)

    print("\n      --- BUSINESS IMPACT ---")
    print(f"      Predicted churners : {biz['predicted_churners']:,} ({biz['churn_rate_pct']}%)")
    print(f"      High Risk          : {biz['high_risk_count']:,} customers")
    print(f"      Medium Risk        : {biz['medium_risk_count']:,} customers")
    print(f"      Revenue at Risk    : ${biz['total_revenue_at_risk']:,.0f} / year")

    print("\n[5/5] Generating BI Report...")
    generate_bi_report(metrics, biz, feature_importance_df, df_segmented, output_path)

    # Save the full dataset to CSV for Tableau/Power BI integration
    csv_path = "customer_churn_dataset.csv"
    df_segmented.to_csv(csv_path, index=False)
    print(f"  Dataset exported    → {csv_path}")

    print("\n" + "=" * 60)
    print("  PIPELINE COMPLETE")
    print(f"  BI Report  : {os.path.abspath(output_path)}")
    print(f"  CSV Export : {os.path.abspath(csv_path)}")
    print("=" * 60)


if __name__ == "__main__":
    main()
