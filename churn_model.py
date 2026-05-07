import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix,
)


def train_model(X: np.ndarray, y: np.ndarray):
    """Trains a Logistic Regression classifier and returns model + split data."""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=1000, random_state=42, C=1.0)
    model.fit(X_train, y_train)

    return model, X_train, X_test, y_train, y_test


def evaluate_model(model, X_test: np.ndarray, y_test: np.ndarray) -> dict:
    """Returns classification metrics as a dictionary."""
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    cm = confusion_matrix(y_test, y_pred)
    tn, fp, fn, tp = cm.ravel()

    metrics = {
        "accuracy": round(accuracy_score(y_test, y_pred) * 100, 2),
        "precision": round(precision_score(y_test, y_pred) * 100, 2),
        "recall": round(recall_score(y_test, y_pred) * 100, 2),
        "f1_score": round(f1_score(y_test, y_pred) * 100, 2),
        "roc_auc": round(roc_auc_score(y_test, y_prob) * 100, 2),
        "true_positives": int(tp),
        "false_positives": int(fp),
        "true_negatives": int(tn),
        "false_negatives": int(fn),
        "test_size": len(y_test),
    }
    return metrics


def get_feature_importance(model, feature_names: list) -> pd.DataFrame:
    """Returns a sorted DataFrame of feature coefficients (importance)."""
    coefs = model.coef_[0]
    importance_df = pd.DataFrame({
        "feature": feature_names,
        "coefficient": coefs,
        "abs_importance": np.abs(coefs),
    }).sort_values("abs_importance", ascending=False).reset_index(drop=True)
    importance_df["rank"] = importance_df.index + 1
    return importance_df


def predict_churn_probabilities(model, X: np.ndarray, df_original: pd.DataFrame) -> pd.DataFrame:
    """Adds churn probability and binary prediction columns to the original DataFrame."""
    probs = model.predict_proba(X)[:, 1]
    predictions = model.predict(X)

    result = df_original.copy()
    result["churn_probability"] = np.round(probs, 4)
    result["predicted_churn"] = predictions
    return result


def business_impact(df_with_preds: pd.DataFrame) -> dict:
    """Estimates revenue at risk from predicted churners."""
    high_risk = df_with_preds[df_with_preds["risk_segment"] == "High Risk"]
    medium_risk = df_with_preds[df_with_preds["risk_segment"] == "Medium Risk"]
    low_risk = df_with_preds[df_with_preds["risk_segment"] == "Low Risk"]

    def _annual_revenue(subset):
        return round((subset["monthly_charge"] * 12).sum(), 2)

    total_customers = len(df_with_preds)
    churners_predicted = int(df_with_preds["predicted_churn"].sum())

    return {
        "total_customers": total_customers,
        "predicted_churners": churners_predicted,
        "churn_rate_pct": round(churners_predicted / total_customers * 100, 1),
        "high_risk_count": len(high_risk),
        "medium_risk_count": len(medium_risk),
        "low_risk_count": len(low_risk),
        "revenue_at_risk_high": _annual_revenue(high_risk),
        "revenue_at_risk_medium": _annual_revenue(medium_risk),
        "total_revenue_at_risk": _annual_revenue(high_risk) + _annual_revenue(medium_risk),
        "avg_monthly_charge_churners": round(
            df_with_preds[df_with_preds["predicted_churn"] == 1]["monthly_charge"].mean(), 2
        ),
    }
