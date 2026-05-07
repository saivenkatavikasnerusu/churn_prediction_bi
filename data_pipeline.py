import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler


def generate_customer_data(n=800, seed=42) -> pd.DataFrame:
    """Generates a realistic customer dataset with churn labels."""
    rng = np.random.default_rng(seed)

    tenure = rng.integers(1, 72, n)           # months with company
    age = rng.integers(22, 65, n)
    monthly_charge = rng.uniform(20, 120, n).round(2)
    num_products = rng.integers(1, 5, n)
    support_tickets = rng.integers(0, 10, n)
    last_login_days = rng.integers(0, 180, n)  # days since last login

    contracts = rng.choice(["Month-to-Month", "One Year", "Two Year"],
                           n, p=[0.50, 0.30, 0.20])
    payment_methods = rng.choice(
        ["Credit Card", "Bank Transfer", "Electronic Check", "Mailed Check"], n)
    internet_service = rng.choice(["Fiber Optic", "DSL", "No Service"],
                                  n, p=[0.45, 0.40, 0.15])
    gender = rng.choice(["Male", "Female"], n)

    # Churn probability influenced by realistic business factors
    churn_score = (
        0.40 * (contracts == "Month-to-Month").astype(float)
        - 0.25 * np.clip(tenure / 72, 0, 1)
        + 0.20 * np.clip(support_tickets / 10, 0, 1)
        + 0.15 * np.clip(last_login_days / 180, 0, 1)
        - 0.10 * np.clip(num_products / 4, 0, 1)
        + 0.10 * (internet_service == "Fiber Optic").astype(float)
        + rng.uniform(-0.05, 0.05, n)         # noise
    )
    churn_prob = 1 / (1 + np.exp(-4 * (churn_score - 0.35)))
    churned = (rng.uniform(0, 1, n) < churn_prob).astype(int)

    df = pd.DataFrame({
        "customer_id": [f"CUST{str(i).zfill(4)}" for i in range(1, n + 1)],
        "age": age,
        "gender": gender,
        "tenure_months": tenure,
        "contract_type": contracts,
        "internet_service": internet_service,
        "payment_method": payment_methods,
        "monthly_charge": monthly_charge,
        "num_products": num_products,
        "support_tickets_6mo": support_tickets,
        "days_since_last_login": last_login_days,
        "churned": churned,
    })

    return df


def preprocess(df: pd.DataFrame):
    """Encodes categoricals, scales numerics, returns X, y, feature names."""
    df = df.copy()

    label_cols = ["gender", "contract_type", "internet_service", "payment_method"]
    encoders = {}
    for col in label_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    feature_cols = [
        "age", "gender", "tenure_months", "contract_type", "internet_service",
        "payment_method", "monthly_charge", "num_products",
        "support_tickets_6mo", "days_since_last_login",
    ]

    X = df[feature_cols].values
    y = df["churned"].values

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, feature_cols, df, scaler, encoders


def segment_customers(df: pd.DataFrame) -> pd.DataFrame:
    """Assigns a risk segment to each customer based on churn probability column."""
    df = df.copy()

    def _segment(prob):
        if prob >= 0.70:
            return "High Risk"
        elif prob >= 0.40:
            return "Medium Risk"
        else:
            return "Low Risk"

    df["risk_segment"] = df["churn_probability"].apply(_segment)
    return df
