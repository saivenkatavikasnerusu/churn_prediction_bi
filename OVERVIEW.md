# Project Overview — Customer Churn Prediction & BI Reporting System

## Business Problem

Customer churn is one of the top revenue threats for subscription-based businesses (telecom, SaaS, banking, insurance). Losing a customer costs 5–7x more than retaining one. Most companies react to churn after it happens — this project makes it proactive.

By predicting which customers are likely to leave before they do, business teams can intervene with targeted retention campaigns, contract upgrade offers, or personalized service recovery — saving revenue that would otherwise be lost.

## Who This Is For

- Business Analysts and Data Analysts moving into predictive analytics roles
- Hiring managers evaluating Python ML skills in a business context
- Analytics teams that want a lightweight churn prediction template they can adapt

## Real-World Application

Churn prediction systems like this are used at:
- **Telecom companies** — identifying customers about to switch providers
- **SaaS firms** — catching users about to cancel subscriptions
- **Banks** — identifying account holders likely to close accounts
- **Insurance** — spotting policyholders at renewal risk

This project follows the exact methodology used in real enterprise analytics teams:
1. Build customer feature dataset from transactional and behavioral data
2. Train a classification model to score churn probability
3. Segment customers by risk tier
4. Quantify revenue at risk per segment
5. Deliver actionable recommendations to retention teams

## Architecture

```
Data Generation (800 Customers)
           ↓
   Feature Engineering
   (encode, scale, derive)
           ↓
   Logistic Regression Model
   ┌────────────────────────────┐
   │ Train on 75% of customers  │
   │ Test on 25% of customers   │
   │ Evaluate: Acc, AUC, F1     │
   └────────────────────────────┘
           ↓
   Churn Probability Scores (0–1)
           ↓
   Risk Segmentation
   High Risk (≥70%) | Medium (40–70%) | Low (<40%)
           ↓
   Business Impact Calculation
   (Revenue at Risk per Segment)
           ↓
   Excel BI Report + CSV Export
   (Ready for Tableau/Power BI)
```

## Why Logistic Regression?

Logistic Regression is the gold standard for churn prediction in business settings because:
- It outputs a probability (0–1) — not just a yes/no label
- Coefficients are interpretable — business can understand WHY customers churn
- It runs fast on standard hardware
- It avoids overfitting on small-to-medium datasets
- Results are explainable to non-technical stakeholders

## Key Outputs

| Output | Purpose |
|---|---|
| Churn Probability Score | Prioritize which customers to contact first |
| Risk Segment | Group customers for different retention campaigns |
| Feature Importance | Tell the business WHAT causes churn |
| Revenue at Risk | Quantify the dollar impact of inaction |
| High Risk Customer List | Actionable list for the retention team |

## Business Value

- **Proactive retention**: Contact at-risk customers before they leave
- **Resource allocation**: Focus retention budget on High Risk segment first
- **Revenue protection**: Quantify the dollar impact of the churn problem
- **Strategic insights**: Feature importance reveals root causes to fix
- **Reusable pipeline**: Swap in real customer data to deploy in production
