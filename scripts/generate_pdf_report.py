"""Generate the 8-10 page Solution Report PDF (no code, diagrams/tables/hand-worked examples)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

BASE_DIR = "/Users/ayushparate/Desktop/ML Case study"
OUT_PDF = os.path.join(BASE_DIR, "Campus_Canteen_Rush_Predictor_Solution_Report.pdf")

NAVY = colors.HexColor("#1B365D")
TEAL = colors.HexColor("#0E7490")
LIGHT_BG = colors.HexColor("#F1F5F9")
ACCENT_BG = colors.HexColor("#E0F2FE")
BORDER = colors.HexColor("#CBD5E1")
DARK_TEXT = colors.HexColor("#1E293B")
MUTED_TEXT = colors.HexColor("#475569")


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(MUTED_TEXT)
    canvas.drawString(2 * cm, 1.2 * cm, "Case Study No. 120 | Campus Canteen Rush-Hour Predictor")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.55 * cm, A4[0] - 2 * cm, 1.55 * cm)
    canvas.restoreState()


def make_flowchart() -> Drawing:
    """Create a vector ML lifecycle & deployment flowchart."""
    d = Drawing(460, 95)
    boxes = [
        (5, 30, 80, 42, "1. Inputs\n(Slot, Day,\nExam, Event,\nWeather)"),
        (100, 30, 80, 42, "2. Encoding\n(One-Hot +\nStandard\nScaling)"),
        (195, 30, 85, 42, "3. Gradient\nBoosting\nClassifier"),
        (295, 30, 80, 42, "4. Calibrated\nProbabilities\n(L / M / H)"),
        (390, 30, 68, 42, "5. Staffing\n& Prep\nAction"),
    ]
    for i, (x, y, w, h, label) in enumerate(boxes):
        fill = ACCENT_BG if i in (2, 4) else LIGHT_BG
        stroke = TEAL if i in (2, 4) else NAVY
        d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=fill, strokeColor=stroke, strokeWidth=1.2))
        lines = label.split("\n")
        start_y = y + h - 11
        for li, txt in enumerate(lines):
            d.add(String(x + w / 2, start_y - li * 8.5, txt, textAnchor="middle",
                         fontName="Helvetica-Bold" if li == 0 else "Helvetica",
                         fontSize=7.2, fillColor=DARK_TEXT))
        if i < len(boxes) - 1:
            nx = boxes[i + 1][0]
            cy = y + h / 2
            d.add(Line(x + w, cy, nx - 4, cy, strokeColor=NAVY, strokeWidth=1.2))
            d.add(Polygon([nx - 4, cy + 3, nx, cy, nx - 4, cy - 3], fillColor=NAVY, strokeColor=NAVY))
    return d


def styled_table(data, col_widths, header_bg=NAVY):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8.5),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.2),
        ("LEADING", (0, 1), (-1, -1), 11),
        ("TEXTCOLOR", (0, 1), (-1, -1), DARK_TEXT),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 1), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
    ]))
    return t


def build_pdf():
    doc = SimpleDocTemplate(
        OUT_PDF, pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=1.8 * cm, bottomMargin=2.0 * cm,
        title="Campus Canteen Rush-Hour Predictor - Solution Report"
    )
    styles = getSampleStyleSheet()
    s_title = ParagraphStyle("TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold",
                             fontSize=20, leading=24, textColor=NAVY, alignment=TA_LEFT, spaceAfter=6)
    s_sub = ParagraphStyle("SubCustom", parent=styles["Normal"], fontName="Helvetica",
                           fontSize=11, leading=15, textColor=TEAL, spaceAfter=14)
    s_h1 = ParagraphStyle("H1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold",
                          fontSize=13.5, leading=17, textColor=NAVY, spaceBefore=12, spaceAfter=6)
    s_h2 = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold",
                          fontSize=10.8, leading=14, textColor=TEAL, spaceBefore=8, spaceAfter=4)
    s_body = ParagraphStyle("BodyCustom", parent=styles["Normal"], fontName="Helvetica",
                            fontSize=9.5, leading=13.5, textColor=DARK_TEXT, alignment=TA_JUSTIFY, spaceAfter=6)
    s_box = ParagraphStyle("BoxCustom", parent=styles["Normal"], fontName="Helvetica",
                           fontSize=9.0, leading=12.8, textColor=DARK_TEXT, alignment=TA_LEFT)
    s_cell = ParagraphStyle("CellCustom", parent=styles["Normal"], fontName="Helvetica",
                            fontSize=8.0, leading=10.8, textColor=DARK_TEXT)
    s_cell_b = ParagraphStyle("CellBold", parent=s_cell, fontName="Helvetica-Bold")

    story = []

    # ---------------- PAGE 1: COVER / EXECUTIVE SUMMARY ----------------
    story.append(Spacer(1, 0.5 * cm))
    story.append(Paragraph("B.Tech CSE (2025–29) | Semester III — Machine Learning Fundamentals", s_sub))
    story.append(Paragraph("Case Study No. 120: Campus Canteen Rush-Hour Predictor on Streamlit Community Cloud", s_title))
    story.append(Paragraph("Module IX – Neural Networks & Model Deployment Basics (CO5) | Solution Report", s_sub))

    meta_data = [
        [Paragraph("<b>Course</b>", s_cell_b), Paragraph("Machine Learning Fundamentals (CO5)", s_cell),
         Paragraph("<b>Problem Type</b>", s_cell_b), Paragraph("3-Class Supervised Classification", s_cell)],
        [Paragraph("<b>Dataset</b>", s_cell_b), Paragraph("800 Synthetic Half-Hour Slots (50 Days × 16 Slots)", s_cell),
         Paragraph("<b>Selected Model</b>", s_cell_b), Paragraph("Gradient Boosting Classifier (81.9% Test Acc)", s_cell)],
        [Paragraph("<b>Deployment</b>", s_cell_b), Paragraph("Streamlit Community Cloud (Joblib Pipeline)", s_cell),
         Paragraph("<b>Target Users</b>", s_cell_b), Paragraph("Canteen Manager & Kitchen Shift Supervisors", s_cell)],
    ]
    story.append(styled_table(meta_data, [2.6 * cm, 5.9 * cm, 2.8 * cm, 5.7 * cm], header_bg=TEAL))
    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("1. Executive Summary & Problem Understanding", s_h1))
    story.append(Paragraph(
        "A college canteen operates under sharp, recurring demand swings within a single day. Between 09:00 and 10:00, "
        "when most students are in lectures, counter queues are minimal; between 12:30 and 13:30, hundreds of students "
        "arrive simultaneously, creating bottlenecks, long wait times, and stockouts. Conversely, preparing peak-level "
        "food batches on a quiet Saturday or during an uncrowded afternoon causes perishable food waste and idle staff.",
        s_body
    ))
    story.append(Paragraph(
        "<b>Objective:</b> Build an interpretable, probability-calibrated decision-support tool that predicts whether any "
        "upcoming half-hour slot (08:00–16:00) will experience <b>Low</b>, <b>Medium</b>, or <b>High</b> rush based on "
        "five observable operational inputs: half-hour time slot, weekday, exam week flag, campus event flag, and weather. "
        "Deploy the final model as a public web application on Streamlit Community Cloud so supervisors can check slot "
        "forecasts from any laptop or mobile phone.",
        s_body
    ))

    story.append(Paragraph("End-to-End Prediction & Decision Flow", s_h2))
    story.append(make_flowchart())
    story.append(Spacer(1, 0.3 * cm))

    story.append(Paragraph("Key Decision Justification: Three-Class Granularity (Low / Medium / High)", s_h2))
    story.append(Paragraph(
        "<b>Why this choice?</b> Canteen staffing and batch cooking are discrete operational levers: 2 staff (1 counter) for Low, "
        "3 staff (2 counters) for Medium, and 4–5 staff (all 3 counters + 40% extra batch prep) for High. Three ordered classes "
        "map directly to these three shift configurations.<br/>"
        "<b>Why not alternatives?</b> Exact headcount regression (e.g., predicting 73 vs. 81 students) adds false precision without "
        "changing the staffing decision, while binary classification (Rush vs. No-Rush) blurs moderate tea-break traffic with "
        "full lunch-hour congestion.",
        s_body
    ))

    story.append(PageBreak())

    # ---------------- PAGE 2: ASSUMPTIONS & DATA GENERATION ----------------
    story.append(Paragraph("2. Assumptions & Synthetic Data Reasoning", s_h1))
    story.append(Paragraph(
        "Because no historical POS (Point-of-Sale) dataset was supplied, a structured synthetic dataset of <b>800 half-hour slots</b> "
        "was designed to mirror realistic college canteen dynamics over <b>50 operating days</b> (Monday–Saturday, ~8.3 academic weeks) "
        "across <b>16 daily slots</b> from 08:00–08:30 to 15:30–16:00.",
        s_body
    ))

    assump_data = [
        ["Assumption Area", "Stated Assumption & Illustrative Numbers", "Operational Rationale"],
        [Paragraph("<b>Operating Schedule</b>", s_cell_b),
         Paragraph("50 days (Mon–Sat), 16 half-hour slots/day (08:00–16:00) = 800 slots.", s_cell),
         Paragraph("Covers breakfast, mid-morning break, lunch peak, and afternoon tea.", s_cell)],
        [Paragraph("<b>Latent Footfall Score</b>", s_cell_b),
         Paragraph("Latent demand score (0–115 scale) with Gaussian noise (std = 6.5). Low &lt; 46, Medium 46–71, High ≥ 72.", s_cell),
         Paragraph("Produces realistic class balance: 32.8% Low (262), 39.1% Medium (313), 28.1% High (225).", s_cell)],
        [Paragraph("<b>Base Time-of-Day Curve</b>", s_cell_b),
         Paragraph("Lunch (12:00–14:00) base score 72–88; mid-morning break (10:30–11:30) 56–62; lecture hours (09:00–10:30) 28–35.", s_cell),
         Paragraph("Reflects synchronized college bell schedules.", s_cell)],
        [Paragraph("<b>Weekday Effect</b>", s_cell_b),
         Paragraph("Mon–Thu (+3 to +5), Fri (-2), Sat (-22 baseline due to half-day schedule).", s_cell),
         Paragraph("Saturdays have fewer regular classes unless a campus event is held.", s_cell)],
        [Paragraph("<b>Non-Linear Interactions</b>", s_cell_b),
         Paragraph("Exam week: +14 at 08:00/15:00 (coffee), -12 at lunch. Event on Sat: +26. Rainy midday: +9.", s_cell),
         Paragraph("Captures real-world conditional shifts rather than flat additive effects.", s_cell)],
    ]
    story.append(styled_table(assump_data, [3.5 * cm, 7.2 * cm, 6.3 * cm]))
    story.append(Spacer(1, 0.35 * cm))

    story.append(Paragraph("Hand-Worked Illustrative Example: Computing Latent Rush Score", s_h2))
    story.append(Paragraph(
        "Consider two contrasting scenarios using our domain scoring rules:<br/>"
        "• <b>Scenario A (Tuesday, 12:30–13:00, Normal Week, No Event, Rainy):</b> "
        "Base (88) + Tuesday (+5) + Rainy (+13) + Rainy×Midday (+9) = <b>115</b> → Well above 72 → <b>High Rush</b>.<br/>"
        "• <b>Scenario B (Saturday, 12:30–13:00, Normal Week, Campus Event = Yes, Sunny):</b> "
        "Base (88) + Saturday (-22) + Sunny (-3) + Event×Saturday (+26) = <b>89</b> → Above 72 → <b>High Rush</b> "
        "(whereas without the event, Saturday lunch would be 88 - 22 - 3 = 63, i.e., Medium Rush).",
        s_body
    ))

    story.append(Paragraph("Why 800 Synthetic Slots? Why Not Alternatives?", s_h2))
    story.append(Paragraph(
        "<b>Why this choice?</b> 800 rows (50 days × 16 slots) is large enough for 5-fold cross-validation (640 training rows, "
        "160 holdout test rows) to yield stable error estimates across all three classes, while remaining fast to train locally.<br/>"
        "<b>Why not 100 rows or 10,000 rows?</b> Fewer than 200 rows would leave rare combinations (e.g., Rainy + Event + Exam Week) "
        "under-represented; 10,000+ rows would artificially inflate model accuracy by memorizing synthetic noise rather than "
        "reflecting realistic single-semester canteen data availability.",
        s_body
    ))

    story.append(PageBreak())

    # ---------------- PAGE 3: DATA & FEATURE ANALYSIS + LIFECYCLE TABLE ----------------
    story.append(Paragraph("3. Data & Feature Analysis (Lifecycle Stage Table)", s_h1))
    story.append(Paragraph(
        "The table below maps the complete Machine Learning lifecycle for the Campus Canteen Rush-Hour Predictor, "
        "from initial problem framing through post-deployment monitoring.",
        s_body
    ))

    lifecycle_data = [
        ["Lifecycle Stage", "Key Activities & Decisions", "Artifact / Output"],
        [Paragraph("<b>1. Problem</b>", s_cell_b),
         Paragraph("Define 3-class target (Low/Medium/High) aligned to 3 discrete canteen staffing levels; identify 5 pre-slot observable inputs.", s_cell),
         Paragraph("Problem Charter & Staffing Matrix", s_cell)],
        [Paragraph("<b>2. Data</b>", s_cell_b),
         Paragraph("Generate 800 half-hour slots with domain interactions; verify zero missing values and balanced class proportions (32.8% / 39.1% / 28.1%).", s_cell),
         Paragraph("canteen_rush_800.csv (800 × 6)", s_cell)],
        [Paragraph("<b>3. Model</b>", s_cell_b),
         Paragraph("Build ColumnTransformer (OneHotEncoder for slot/weekday/weather + StandardScaler for binary flags); compare 4 Scikit-Learn classifiers.", s_cell),
         Paragraph("canteen_rush_pipeline.joblib", s_cell)],
        [Paragraph("<b>4. Evaluation</b>", s_cell_b),
         Paragraph("Run 5-fold Stratified CV + 20% holdout test; evaluate Macro F1, Accuracy, Log Loss (calibration), and asymmetric staffing cost.", s_cell),
         Paragraph("Comparison Table & Confusion Matrix", s_cell)],
        [Paragraph("<b>5. Deployment</b>", s_cell_b),
         Paragraph("Wrap pipeline in Streamlit app with sidebar inputs, calibrated probabilities, full-day forecast, and About page; pin exact versions.", s_cell),
         Paragraph("app.py + requirements.txt on Streamlit Cloud", s_cell)],
        [Paragraph("<b>6. Monitoring</b>", s_cell_b),
         Paragraph("Log weekly manager feedback vs. predictions; track semester timetable changes, weather shifts, and High-rush recall drift.", s_cell),
         Paragraph("Monthly Drift & Retraining Log", s_cell)],
    ]
    story.append(styled_table(lifecycle_data, [2.8 * cm, 9.7 * cm, 4.5 * cm]))
    story.append(Spacer(1, 0.35 * cm))

    story.append(Paragraph("Rush Distribution Across Half-Hour Slots", s_h2))
    img_slot = Image(os.path.join(BASE_DIR, "assets", "slot_rush_distribution.png"), width=16.5 * cm, height=7.4 * cm)
    story.append(img_slot)
    story.append(Paragraph(
        "<i>Figure 1: Stacked distribution of Low, Medium, and High rush across the 16 half-hour slots (n = 800). "
        "Peak High rush concentrates in 12:00–14:00, while secondary Medium spikes appear at 10:30–11:30 and 15:00–16:00.</i>",
        s_box
    ))

    story.append(PageBreak())

    # ---------------- PAGE 4: FEATURE ENGINEERING JUSTIFICATION ----------------
    story.append(Paragraph("3.1 Feature Encoding & Preprocessing Justification", s_h1))
    feat_data = [
        ["Feature", "Type & Values", "Encoding Choice & Justification", "Why Not Alternative?"],
        [Paragraph("<b>slot</b>", s_cell_b),
         Paragraph("Categorical (16 half-hour intervals, 08:00–16:00)", s_cell),
         Paragraph("<b>One-Hot Encoding:</b> Captures non-monotonic spikes (e.g., 10:30 break vs. 09:30 class).", s_cell),
         Paragraph("Ordinal integer (0–15) falsely assumes rush increases linearly with time.", s_cell)],
        [Paragraph("<b>weekday</b>", s_cell_b),
         Paragraph("Categorical (Mon–Sat)", s_cell),
         Paragraph("<b>One-Hot Encoding:</b> Isolates Saturday drop-off and Friday afternoon dip cleanly.", s_cell),
         Paragraph("Integer encoding (1–6) forces linear ordering between Mon and Sat.", s_cell)],
        [Paragraph("<b>weather</b>", s_cell_b),
         Paragraph("Categorical (Sunny, Cloudy, Rainy)", s_cell),
         Paragraph("<b>One-Hot Encoding:</b> Separates Rainy indoor crowding from Sunny dispersal.", s_cell),
         Paragraph("Label encoding (0,1,2) introduces arbitrary distance between Cloudy and Rainy.", s_cell)],
        [Paragraph("<b>exam_week</b>", s_cell_b),
         Paragraph("Binary (0 = No, 1 = Yes)", s_cell),
         Paragraph("<b>StandardScaler:</b> Preserves binary indicator while stabilizing MLP gradient descent.", s_cell),
         Paragraph("Leaving unscaled hurts neural network convergence speed.", s_cell)],
        [Paragraph("<b>event_flag</b>", s_cell_b),
         Paragraph("Binary (0 = No, 1 = Yes)", s_cell),
         Paragraph("<b>StandardScaler:</b> Uniform scaling alongside exam_week inside ColumnTransformer.", s_cell),
         Paragraph("Manual pre-encoding outside Pipeline risks train-test leakage.", s_cell)],
    ]
    story.append(styled_table(feat_data, [2.3 * cm, 3.6 * cm, 5.8 * cm, 5.3 * cm]))
    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("4. Model Reasoning: Baseline to Advanced", s_h1))
    story.append(Paragraph(
        "Following best practices from Module IX, we evaluate a progression of four classifiers from interpretable linear "
        "baselines to tree ensembles and a neural network, using identical 5-fold Stratified Cross-Validation on the 640-row "
        "training split and a locked 160-row holdout test set:",
        s_body
    ))
    story.append(Paragraph(
        "1. <b>Logistic Regression (Linear Baseline):</b> Learns additive weights for each one-hot feature. Fast and "
        "interpretable, but cannot natively model conditional interactions (e.g., Event × Saturday or Exam × 08:30) without "
        "manual polynomial feature engineering.<br/>"
        "2. <b>Random Forest (Bagged Decision Trees):</b> Averages 200 deep trees (max_depth=10) to capture non-linear "
        "interactions and reduce variance. However, bagged voting often pushes predicted probabilities away from 0 and 1, "
        "degrading probability calibration (Log Loss).<br/>"
        "3. <b>MLP Neural Network (Module IX — 2 Hidden Layers: 64, 32):</b> Universal function approximator with early "
        "stopping. Capable of learning smooth interactions, but on 800 tabular rows with 27 one-hot columns it exhibits "
        "higher fold-to-fold variance (CV Std = 0.0472) and poorer probability calibration.<br/>"
        "4. <b>Gradient Boosting (Sequential Boosted Trees — Selected Model):</b> Builds 150 shallow trees (max_depth=3, "
        "learning_rate=0.08) sequentially, where each tree corrects the residual errors of prior trees via multinomial "
        "deviance loss. Shallow depth-3 trees naturally capture 2-way and 3-way feature interactions without overfitting.",
        s_body
    ))

    story.append(PageBreak())

    # ---------------- PAGE 5: MODEL COMPARISON & CALIBRATION ----------------
    story.append(Paragraph("4.1 Cross-Validation & Holdout Test Results", s_h1))
    comp_data = [
        ["Model", "CV Accuracy (± Std)", "CV Macro F1", "CV Log Loss", "Test Accuracy", "Test Macro F1", "Test Log Loss"],
        ["Gradient Boosting", "0.7969 (± 0.0383)", "0.8006", "0.5182", "0.8187", "0.8218", "0.4884"],
        ["Random Forest", "0.7891 (± 0.0305)", "0.7915", "0.6062", "0.8125", "0.8155", "0.5797"],
        ["Logistic Regression", "0.7812 (± 0.0280)", "0.7843", "0.5205", "0.8000", "0.8040", "0.5155"],
        ["MLP Neural Network", "0.7797 (± 0.0472)", "0.7827", "0.5910", "0.7812", "0.7838", "0.6810"],
    ]
    story.append(styled_table(comp_data, [3.6 * cm, 2.7 * cm, 2.0 * cm, 2.0 * cm, 2.2 * cm, 2.2 * cm, 2.3 * cm]))
    story.append(Spacer(1, 0.3 * cm))

    img_comp = Image(os.path.join(BASE_DIR, "assets", "model_comparison_chart.png"), width=15.0 * cm, height=7.2 * cm)
    story.append(img_comp)
    story.append(Paragraph(
        "<i>Figure 2: 5-Fold Cross-Validation and Holdout Test comparison. Gradient Boosting leads across all three accuracy/F1 metrics.</i>",
        s_box
    ))
    story.append(Spacer(1, 0.25 * cm))

    story.append(Paragraph("4.2 Probability Calibration Discussion", s_h2))
    story.append(Paragraph(
        "In canteen operations, <b>how confident</b> the model is matters as much as the top predicted label. "
        "Log Loss penalizes confident wrong predictions heavily and measures probability calibration. "
        "Gradient Boosting achieves the lowest Log Loss (<b>0.5182 CV / 0.4884 Test</b>), outperforming Random Forest "
        "(0.5797 Test) and MLP (0.6810 Test).",
        s_body
    ))
    story.append(Paragraph(
        "<b>Hand-Worked Calibration & Threshold Example:</b> Suppose for a 11:30–12:00 slot on a Cloudy Friday, the model "
        "outputs P(Low) = 0.08, P(Medium) = 0.54, P(High) = 0.38. Although the argmax label is <i>Medium</i>, a 38% chance "
        "of High rush is operationally significant. Using calibrated probabilities, a manager can apply a risk-aware rule: "
        "<i>\"If P(High) ≥ 0.35, keep 1 extra staff member on standby.\"</i> Uncalibrated models (like overconfident MLPs or "
        "margin-distorted Random Forests) make such threshold rules unreliable.",
        s_body
    ))

    story.append(PageBreak())

    # ---------------- PAGE 6: EVALUATION PLAN ----------------
    story.append(Paragraph("5. Evaluation Plan: Time-Aware Validation & User-Impact Metrics", s_h1))
    story.append(Paragraph(
        "<b>Why Macro F1 and Log Loss? Why not Accuracy alone?</b><br/>"
        "Accuracy treats all errors equally and can hide poor performance on a minority class. Macro F1 averages F1 equally "
        "across Low, Medium, and High, ensuring the model does not sacrifice High-rush recall to boost overall accuracy. "
        "Log Loss verifies that probability outputs shown in the Streamlit UI are trustworthy.",
        s_body
    ))

    story.append(Paragraph("Time-Aware Evaluation Strategy (Production Readiness)", s_h2))
    story.append(Paragraph(
        "In this case study, 5-fold Stratified CV is valid because the 50 synthetic days were generated independently. "
        "However, once deployed on real POS logs, <b>temporal autocorrelation</b> exists (e.g., a 3-day college fest or "
        "changing semester attendance). Random shuffling would leak future weeks into training. Therefore, production "
        "retraining must use <b>rolling-origin time-series splits</b>: train on Weeks 1–6, validate on Week 7; train on "
        "Weeks 1–7, validate on Week 8.",
        s_body
    ))

    story.append(Paragraph("Test Set Confusion Matrix & Per-Class Performance (Gradient Boosting)", s_h2))
    img_cm = Image(os.path.join(BASE_DIR, "assets", "confusion_matrix.png"), width=9.5 * cm, height=7.6 * cm)
    story.append(img_cm)
    story.append(Paragraph(
        "<i>Figure 3: Holdout test confusion matrix (n = 160). Low F1 = 0.87 (support 52), Medium F1 = 0.78 (support 63), "
        "High F1 = 0.82 (support 45). Overall Test Accuracy = 81.87%, Macro F1 = 0.8218.</i>",
        s_box
    ))

    story.append(Paragraph("User-Impact Cost Matrix (Hand-Worked Operational Analysis)", s_h2))
    cost_data = [
        ["Error Type", "Operational Consequence", "Estimated Cost / Slot", "Mitigation"],
        ["Predict Low, Actual High", "Severe queue delays, walkouts, lost sales", "₹2,500 (High Impact)", "Lower High-alert threshold to P(High) ≥ 0.35"],
        ["Predict High, Actual Low", "Over-staffing & perishable food waste", "₹900 (Moderate Impact)", "Use staggered prep batches"],
        ["Adjacent Error (Low↔Med or Med↔High)", "Minor wait time or slight surplus", "₹300–₹500 (Low Impact)", "Monitor Medium boundary"],
    ]
    story.append(styled_table(cost_data, [3.8 * cm, 5.2 * cm, 3.2 * cm, 4.8 * cm]))

    story.append(PageBreak())

    # ---------------- PAGE 7: DECISION & RISK PLAN ----------------
    story.append(Paragraph("6. Decision & Risk Plan (Risk Register)", s_h1))
    story.append(Paragraph(
        "Deploying an ML predictor into a live campus canteen introduces operational, fairness, and data-drift risks. "
        "The risk register below documents each risk category, its severity, and concrete safeguards.",
        s_body
    ))

    risk_data = [
        ["ID", "Category", "Risk Description", "Likelihood / Impact", "Mitigation & Owner"],
        ["R1", Paragraph("<b>Misuse</b>", s_cell_b),
         Paragraph("Supervisors blindly follow predictions during unmodeled emergencies (e.g., sudden water outage or surprise holiday).", s_cell),
         Paragraph("Medium / High", s_cell),
         Paragraph("Display confidence probabilities alongside labels; train staff that app is decision-support, not autopilot. (Canteen Manager)", s_cell)],
        ["R2", Paragraph("<b>Class Fairness</b>", s_cell_b),
         Paragraph("Model achieves lower F1 on Medium (0.78) than Low (0.87), causing frequent boundary flips near 11:30 and 14:30.", s_cell),
         Paragraph("High / Medium", s_cell),
         Paragraph("Show full 3-class probability bars in UI so managers see 50/50 split slots and prepare flexible buffer stock. (ML Team)", s_cell)],
        ["R3", Paragraph("<b>Concept Drift</b>", s_cell_b),
         Paragraph("New semester timetable changes lunch hour from 12:30 to 13:00, making historical slot weights stale.", s_cell),
         Paragraph("High / High", s_cell),
         Paragraph("Schedule semesterly retraining on real POS logs using rolling time-aware validation. (ML Team)", s_cell)],
        ["R4", Paragraph("<b>Covariate Drift</b>", s_cell_b),
         Paragraph("Monsoon season shifts weather distribution from 20% Rainy to 65% Rainy, stressing midday indoor capacity.", s_cell),
         Paragraph("Medium / Medium", s_cell),
         Paragraph("Monitor input feature distribution monthly; adjust Rainy×Midday staffing capacity. (Operations)", s_cell)],
        ["R5", Paragraph("<b>Deployment / Env</b>", s_cell_b),
         Paragraph("Library version mismatch between training and Streamlit Cloud causes joblib deserialization failure.", s_cell),
         Paragraph("Low / High", s_cell),
         Paragraph("Pin exact library versions in requirements.txt (scikit-learn==1.9.1, joblib==1.6.0). (DevOps)", s_cell)],
    ]
    story.append(styled_table(risk_data, [0.9 * cm, 2.2 * cm, 5.2 * cm, 2.6 * cm, 6.1 * cm]))
    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("7. Deployment Architecture & Post-Deployment Checklist", s_h1))
    story.append(Paragraph(
        "The final Gradient Boosting pipeline (preprocessing + classifier) is serialized using <b>Joblib</b> "
        "(<i>model/canteen_rush_pipeline.joblib</i>) and loaded once at startup via Streamlit's resource cache. "
        "Exact package versions are pinned in <i>requirements.txt</i> to guarantee identical inference behavior on "
        "Streamlit Community Cloud.",
        s_body
    ))

    checklist_data = [
        ["Check Item", "Verification Criteria", "Status"],
        ["Model Pipeline Serialization", "Single Joblib pipeline includes OneHotEncoder + StandardScaler + GradientBoostingClassifier", "Verified"],
        ["Pinned Dependencies", "requirements.txt specifies exact versions (streamlit==1.68.0, scikit-learn==1.9.1, etc.)", "Verified"],
        ["UI & About Page", "Sidebar inputs, 3-class probabilities, full-day forecast table, and About page load cleanly", "Verified (AppTest)"],
        ["GitHub & Cloud Deploy", "Public repo pushed; Streamlit Community Cloud main file set to app.py", "Ready for Push"],
        ["Mobile Responsiveness", "Wide layout + metric cards stack cleanly on 390px mobile viewports", "Verified in Design"],
    ]
    story.append(styled_table(checklist_data, [4.2 * cm, 9.8 * cm, 3.0 * cm], header_bg=TEAL))

    story.append(PageBreak())

    # ---------------- PAGE 8: FINAL RECOMMENDATION & ROADMAP ----------------
    story.append(Paragraph("8. Final Recommendation & Implementation Roadmap", s_h1))
    story.append(Paragraph(
        "<b>Primary Recommendation:</b> Deploy the <b>Gradient Boosting Classifier</b> on Streamlit Community Cloud as the "
        "canteen's daily shift-planning assistant. It delivers the highest cross-validated Macro F1 (<b>0.8006</b>), "
        "the highest holdout test accuracy (<b>81.87%</b>), and the best probability calibration (<b>0.4884</b> Test Log Loss) "
        "among all four evaluated course models.",
        s_body
    ))
    story.append(Paragraph(
        "<b>Why Gradient Boosting Over Alternatives?</b><br/>"
        "• <i>Versus Logistic Regression:</i> Captures non-linear Exam/Event/Weather interactions automatically.<br/>"
        "• <i>Versus Random Forest:</i> Produces better-calibrated probabilities (0.4884 vs. 0.5797 Test Log Loss), "
        "which is essential for risk-aware staffing thresholds.<br/>"
        "• <i>Versus MLP Neural Network:</i> More stable across folds (CV Std 0.0383 vs. 0.0472) and less prone to "
        "overfitting on 800 tabular rows.",
        s_body
    ))

    roadmap_data = [
        ["Phase", "Timeline", "Key Action", "Success Metric"],
        ["Phase 1: Pilot Launch", "Weeks 1–2", "Deploy Streamlit app; supervisors check 12:00–14:00 forecast each morning.", "App uptime > 99%; daily check adoption"],
        ["Phase 2: Real Data Logging", "Weeks 3–6", "Log actual POS bill counts per half-hour slot alongside predictions.", "Collect ≥ 500 real labeled slots"],
        ["Phase 3: Time-Aware Retrain", "End of Sem III", "Retrain Gradient Boosting on real POS data using rolling-origin CV.", "High-rush recall ≥ 85%; waste reduced 15%"],
    ]
    story.append(styled_table(roadmap_data, [3.5 * cm, 2.5 * cm, 6.8 * cm, 4.2 * cm]))
    story.append(Spacer(1, 0.5 * cm))

    story.append(Paragraph("Summary of Deliverables", s_h2))
    story.append(Paragraph(
        "• <b>app.py & model/canteen_rush_pipeline.joblib:</b> Production Streamlit application and serialized ML pipeline.<br/>"
        "• <b>canteen_rush_analysis.ipynb:</b> Executed Jupyter Notebook with EDA, 5-fold CV comparison, and confusion matrix.<br/>"
        "• <b>requirements.txt & README.md:</b> Exact dependency pins and deployment instructions.<br/>"
        "• <b>Solution Report (PDF) & Presentation (PPTX):</b> Complete 8-page technical/business report and 11-slide executive deck.",
        s_body
    ))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Generated PDF: {OUT_PDF}")


if __name__ == "__main__":
    build_pdf()
