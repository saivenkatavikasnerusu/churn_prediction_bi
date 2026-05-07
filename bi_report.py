import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.series import DataPoint
import pandas as pd
from datetime import datetime


NAVY = "1B3A5C"
RED_RISK = "C0392B"
ORANGE_RISK = "E67E22"
GREEN_SAFE = "27AE60"
LIGHT_BLUE = "D6EAF8"
WHITE = "FFFFFF"
LIGHT_GRAY = "F4F6F7"
ACCENT = "2980B9"


def _hdr(cell, bg=NAVY, fc=WHITE, sz=10, bold=True):
    cell.font = Font(bold=bold, color=fc, size=sz)
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def _border(cell):
    s = Side(style="thin", color="BBBBBB")
    cell.border = Border(left=s, right=s, top=s, bottom=s)


def _auto_width(ws, mn=10, mx=40):
    for col in ws.columns:
        w = mn
        for cell in col:
            try:
                w = max(w, len(str(cell.value or "")) + 4)
            except Exception:
                pass
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(w, mx)


def _write_df(ws, df, start_row=1, start_col=1, hdr_bg=ACCENT):
    for ci, col in enumerate(df.columns, start=start_col):
        c = ws.cell(row=start_row, column=ci, value=str(col).replace("_", " ").title())
        _hdr(c, bg=hdr_bg)
        _border(c)

    for ri, row in enumerate(df.itertuples(index=False), start=start_row + 1):
        fill = PatternFill("solid", fgColor=LIGHT_GRAY if ri % 2 == 0 else WHITE)
        for ci, val in enumerate(row, start=start_col):
            c = ws.cell(row=ri, column=ci, value=val)
            c.fill = fill
            c.alignment = Alignment(horizontal="center", vertical="center")
            _border(c)

    return start_row + 1 + len(df)


def generate_bi_report(metrics: dict, business: dict, feature_df: pd.DataFrame,
                        df_full: pd.DataFrame, output_path="Churn_BI_Report.xlsx"):
    wb = openpyxl.Workbook()

    # ── Sheet 1: Executive Dashboard ────────────────────────────────────────
    ws_exec = wb.active
    ws_exec.title = "Executive Dashboard"
    ws_exec.sheet_view.showGridLines = False

    ws_exec.merge_cells("A1:G1")
    tc = ws_exec["A1"]
    tc.value = "CUSTOMER CHURN PREDICTION — BUSINESS INTELLIGENCE REPORT"
    tc.font = Font(bold=True, size=15, color=WHITE)
    tc.fill = PatternFill("solid", fgColor=NAVY)
    tc.alignment = Alignment(horizontal="center", vertical="center")
    ws_exec.row_dimensions[1].height = 35

    ws_exec.merge_cells("A2:G2")
    sc = ws_exec["A2"]
    sc.value = f"Generated: {datetime.now().strftime('%B %d, %Y')}  |  Predictive Analytics Division"
    sc.font = Font(italic=True, size=9, color="666666")
    sc.alignment = Alignment(horizontal="center")

    # KPI cards row
    kpi_blocks = [
        ("Total Customers", f"{business['total_customers']:,}", NAVY),
        ("Predicted Churners", f"{business['predicted_churners']:,}", RED_RISK),
        ("Churn Rate", f"{business['churn_rate_pct']}%", ORANGE_RISK),
        ("Revenue at Risk", f"${business['total_revenue_at_risk']:,.0f}/yr", RED_RISK),
        ("High Risk", f"{business['high_risk_count']:,}", RED_RISK),
        ("Model Accuracy", f"{metrics['accuracy']}%", GREEN_SAFE),
        ("ROC AUC", f"{metrics['roc_auc']}%", ACCENT),
    ]

    ws_exec.row_dimensions[4].height = 18
    ws_exec.row_dimensions[5].height = 50
    ws_exec.row_dimensions[6].height = 22

    for ci, (label, value, color) in enumerate(kpi_blocks, start=1):
        lc = ws_exec.cell(row=4, column=ci, value=label)
        lc.font = Font(bold=True, size=8, color=WHITE)
        lc.fill = PatternFill("solid", fgColor=color)
        lc.alignment = Alignment(horizontal="center", vertical="center")

        vc = ws_exec.cell(row=5, column=ci, value=value)
        vc.font = Font(bold=True, size=13, color=color)
        vc.alignment = Alignment(horizontal="center", vertical="center")
        _border(vc)

    # Recommendations
    recommendations = [
        ("Immediate Action", "High Risk customers", f"Contact {business['high_risk_count']} high-risk customers with retention offers"),
        ("Revenue Protection", "Annual risk exposure", f"${business['total_revenue_at_risk']:,.0f} annual revenue can be saved with proactive retention"),
        ("Contract Strategy", "Month-to-Month risk", "Offer incentives to move Month-to-Month customers to annual contracts"),
        ("Support Escalation", "Ticket volume", "Customers with >5 support tickets in 6 months are 2x more likely to churn"),
        ("Engagement Recovery", "Login frequency", "Customers inactive for 90+ days should receive re-engagement campaigns"),
    ]

    ws_exec.cell(row=8, column=1, value="BUSINESS RECOMMENDATIONS").font = Font(bold=True, size=11, color=NAVY)
    for r, (category, metric, action) in enumerate(recommendations, start=9):
        ws_exec.cell(row=r, column=1, value=category).font = Font(bold=True, size=10)
        ws_exec.cell(row=r, column=2, value=metric).font = Font(color="555555", size=9)
        ws_exec.cell(row=r, column=3, value=action)
        ws_exec.merge_cells(f"C{r}:G{r}")

    _auto_width(ws_exec)

    # ── Sheet 2: Model Performance ───────────────────────────────────────────
    ws_model = wb.create_sheet("Model Performance")
    ws_model.sheet_view.showGridLines = False

    perf_data = [
        ("Accuracy", f"{metrics['accuracy']}%", "Overall correct predictions"),
        ("Precision", f"{metrics['precision']}%", "Of predicted churners, how many actually churned"),
        ("Recall (Sensitivity)", f"{metrics['recall']}%", "Of actual churners, how many were caught"),
        ("F1 Score", f"{metrics['f1_score']}%", "Harmonic mean of precision and recall"),
        ("ROC AUC Score", f"{metrics['roc_auc']}%", "Model's ability to distinguish churners from non-churners"),
    ]

    ws_model.cell(row=2, column=1, value="Model Performance Metrics").font = Font(bold=True, size=13, color=NAVY)

    headers = ["Metric", "Score", "Business Interpretation"]
    for ci, h in enumerate(headers, start=1):
        c = ws_model.cell(row=3, column=ci, value=h)
        _hdr(c)
        _border(c)

    for ri, (metric, score, interp) in enumerate(perf_data, start=4):
        fill = PatternFill("solid", fgColor=LIGHT_GRAY if ri % 2 == 0 else WHITE)
        for ci, val in enumerate([metric, score, interp], start=1):
            c = ws_model.cell(row=ri, column=ci, value=val)
            c.fill = fill
            c.alignment = Alignment(horizontal="center", vertical="center")
            _border(c)

    cm_data = [
        ("", "Predicted: No Churn", "Predicted: Churn"),
        ("Actual: No Churn", metrics["true_negatives"], metrics["false_positives"]),
        ("Actual: Churn", metrics["false_negatives"], metrics["true_positives"]),
    ]

    ws_model.cell(row=11, column=1, value="Confusion Matrix").font = Font(bold=True, size=11, color=NAVY)
    for ri, row in enumerate(cm_data, start=12):
        for ci, val in enumerate(row, start=1):
            c = ws_model.cell(row=ri, column=ci, value=val)
            c.alignment = Alignment(horizontal="center", vertical="center")
            _border(c)
            if ri == 12:
                c.font = Font(bold=True)
                c.fill = PatternFill("solid", fgColor=LIGHT_BLUE)

    _auto_width(ws_model)

    # ── Sheet 3: Feature Importance ──────────────────────────────────────────
    ws_feat = wb.create_sheet("Feature Importance")
    ws_feat.sheet_view.showGridLines = False
    display_feat = feature_df[["rank", "feature", "coefficient", "abs_importance"]].copy()
    display_feat["coefficient"] = display_feat["coefficient"].round(4)
    display_feat["abs_importance"] = display_feat["abs_importance"].round(4)
    end_feat = _write_df(ws_feat, display_feat, start_row=2, hdr_bg=NAVY)

    chart = BarChart()
    chart.type = "bar"
    chart.title = "Feature Importance (Logistic Regression Coefficients)"
    chart.y_axis.title = "Feature"
    chart.x_axis.title = "Absolute Importance"
    data_ref = Reference(ws_feat, min_col=4, min_row=2, max_row=end_feat - 1)
    cats_ref = Reference(ws_feat, min_col=2, min_row=3, max_row=end_feat - 1)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.width = 22
    chart.height = 14
    ws_feat.add_chart(chart, f"F3")
    _auto_width(ws_feat)

    # ── Sheet 4: Risk Segments ───────────────────────────────────────────────
    ws_seg = wb.create_sheet("Risk Segments")
    ws_seg.sheet_view.showGridLines = False

    seg_summary = df_full.groupby("risk_segment").agg(
        customer_count=("customer_id", "count"),
        avg_monthly_charge=("monthly_charge", "mean"),
        avg_tenure_months=("tenure_months", "mean"),
        avg_churn_prob=("churn_probability", "mean"),
    ).round(2).reset_index()
    seg_summary.columns = [c.replace("_", " ").title() for c in seg_summary.columns]
    _write_df(ws_seg, seg_summary, start_row=2, hdr_bg=RED_RISK)

    # Color-code risk segment cells
    risk_colors = {"High Risk": "FADBD8", "Medium Risk": "FDEBD0", "Low Risk": "D5F5E3"}
    for row in ws_seg.iter_rows(min_row=3, max_row=3 + len(seg_summary), min_col=1, max_col=1):
        for cell in row:
            seg_val = cell.value
            if seg_val in risk_colors:
                cell.fill = PatternFill("solid", fgColor=risk_colors[seg_val])

    _auto_width(ws_seg)

    # ── Sheet 5: High Risk Customer List ────────────────────────────────────
    ws_highrisk = wb.create_sheet("High Risk Customers")
    ws_highrisk.sheet_view.showGridLines = False

    high_risk_df = df_full[df_full["risk_segment"] == "High Risk"][[
        "customer_id", "age", "tenure_months", "contract_type",
        "monthly_charge", "support_tickets_6mo", "days_since_last_login",
        "churn_probability", "risk_segment",
    ]].sort_values("churn_probability", ascending=False).head(50).reset_index(drop=True)

    ws_highrisk.cell(row=1, column=1,
                     value=f"Top High-Risk Customers — Immediate Retention Action Required ({len(high_risk_df)} shown)").font = \
        Font(bold=True, size=11, color=RED_RISK)

    _write_df(ws_highrisk, high_risk_df, start_row=2, hdr_bg=RED_RISK)
    _auto_width(ws_highrisk)

    wb.save(output_path)
    print(f"  BI Report saved → {output_path}")
    return output_path
