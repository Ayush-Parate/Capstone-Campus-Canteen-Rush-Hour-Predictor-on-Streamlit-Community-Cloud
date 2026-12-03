"""Generate an 11-slide non-technical executive presentation (PPTX)."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BASE_DIR = "/Users/ayushparate/Desktop/ML Case study"
OUT_PPTX = os.path.join(BASE_DIR, "Campus_Canteen_Rush_Predictor_Presentation.pptx")

NAVY = RGBColor(0x1B, 0x36, 0x5D)
TEAL = RGBColor(0x0E, 0x74, 0x90)
DARK = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x47, 0x55, 0x69)
LIGHT_BG = RGBColor(0xF1, 0xF5, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x1E, 0x84, 0x49)
AMBER = RGBColor(0xB9, 0x77, 0x0E)
RED = RGBColor(0xC0, 0x39, 0x2B)


def add_header(slide, title_text, subtitle_text=""):
    # Top accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(12.1), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Helvetica"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY

    if subtitle_text:
        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.name = "Helvetica"
        p2.font.size = Pt(13.5)
        p2.font.color.rgb = TEAL


def add_bullets(slide, left, top, width, height, items, font_size=15.5):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, (bold_prefix, rest) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r1 = p.add_run()
        r1.text = f"• {bold_prefix}: " if bold_prefix else "• "
        r1.font.name = "Helvetica"
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = NAVY

        r2 = p.add_run()
        r2.text = rest
        r2.font.name = "Helvetica"
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = DARK


def add_card(slide, left, top, width, height, title, body, accent_color=NAVY):
    card = slide.shapes.add_shape(5, Inches(left), Inches(top), Inches(width), Inches(height))  # rounded rect
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BG
    card.line.color.rgb = accent_color
    card.line.width = Pt(1.5)

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.14), Inches(width - 0.36), Inches(height - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Helvetica"
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = accent_color

    p2 = tf.add_paragraph()
    p2.space_before = Pt(6)
    p2.text = body
    p2.font.name = "Helvetica"
    p2.font.size = Pt(13)
    p2.font.color.rgb = DARK


def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Slide 1: Title Slide
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    accent = s1.shapes.add_shape(1, Inches(0.8), Inches(2.1), Inches(1.2), Inches(0.08))
    accent.fill.solid()
    accent.fill.fore_color.rgb = TEAL
    accent.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(2.35), Inches(11.5), Inches(3.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Campus Canteen Rush-Hour Predictor"
    p.font.name = "Helvetica"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(12)
    p2.text = "Smart Staffing & Food Planning via Machine Learning and Streamlit Community Cloud"
    p2.font.name = "Helvetica"
    p2.font.size = Pt(20)
    p2.font.color.rgb = RGBColor(0xBA, 0xE6, 0xFD)

    p3 = tf.add_paragraph()
    p3.space_before = Pt(28)
    p3.text = "Case Study No. 120 | B.Tech CSE (2025–29) Semester III | Machine Learning Fundamentals (CO5)"
    p3.font.name = "Helvetica"
    p3.font.size = Pt(14)
    p3.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    # Slide 2: Business Problem
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "The Problem: Unpredictable Canteen Congestion",
               "Balancing student wait times against food waste and staffing costs")
    add_card(s2, 0.7, 1.55, 5.7, 2.3, "Under-Preparation (Missed High Rush)",
             "• Long queues during 12:30–13:30 lunch breaks\n• Students walk out, causing lost sales\n• Kitchen staff overwhelmed by sudden spikes", RED)
    add_card(s2, 6.9, 1.55, 5.7, 2.3, "Over-Preparation (Missed Low Rush)",
             "• Perishable food wasted on quiet Saturdays\n• Idle counter staff during lecture hours\n• Higher daily operating cost", AMBER)
    add_card(s2, 0.7, 4.2, 11.9, 2.4, "Our Goal",
             "Predict whether each half-hour slot (08:00–16:00) will have Low, Medium, or High rush in advance using 5 simple inputs "
             "(Time Slot, Weekday, Exam Week, Campus Event, Weather), and deliver it as a mobile-friendly web app.", GREEN)

    # Slide 3: End-to-End Solution Flow
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "How the Solution Works",
               "Five simple inputs translated into actionable staffing and kitchen decisions")
    steps = [
        ("1. Inputs", "Supervisor picks Time Slot, Weekday, Exam Week, Event, and Weather."),
        ("2. ML Model", "Gradient Boosting model evaluates learned campus rush patterns."),
        ("3. Probabilities", "Outputs Low / Medium / High likelihoods (e.g., 88% High Rush)."),
        ("4. Action Plan", "Recommends exact counter count, staff size, and food batch size."),
    ]
    for idx, (st_t, st_b) in enumerate(steps):
        add_card(s3, 0.65 + idx * 3.1, 2.0, 2.85, 3.6, st_t, st_b, TEAL if idx % 2 else NAVY)

    # Slide 4: Data & Assumptions
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "Data & Assumptions: 800 Half-Hour Slots",
               "50 operating days (Mon–Sat) × 16 daily slots from 08:00 to 16:00")
    s4.shapes.add_picture(os.path.join(BASE_DIR, "assets", "slot_rush_distribution.png"),
                          Inches(0.6), Inches(1.55), width=Inches(7.6))
    add_bullets(s4, 8.45, 1.65, 4.3, 4.8, [
        ("Balanced Dataset", "32.8% Low (262), 39.1% Medium (313), 28.1% High (225)."),
        ("Clear Lunch Peak", "12:00–14:00 accounts for the majority of High-rush slots."),
        ("Secondary Breaks", "10:30–11:30 & 15:00–16:00 drive Medium snack rushes."),
        ("Why 800 Slots?", "Large enough for reliable 5-fold validation without artificial memorization."),
    ], font_size=14)

    # Slide 5: Key Factors Driving Rush
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "Real-World Interactions Captured by the Model",
               "Why simple averages fail and context matters")
    add_card(s5, 0.7, 1.65, 3.8, 4.6, "Exam Week Shift",
             "During exam weeks, students skip sit-down lunches (-12 score) but crowd the canteen for morning/afternoon coffee (+14 score at 08:30 & 15:00).", NAVY)
    add_card(s5, 4.75, 1.65, 3.8, 4.6, "Campus Events",
             "Normally quiet Saturdays drop sharply (-22), but a Saturday seminar or fest flips lunch straight into High Rush (+26 boost).", TEAL)
    add_card(s5, 8.8, 1.65, 3.8, 4.6, "Rainy Weather",
             "Rainy midday hours push students indoors (+13 base + 9 midday boost), turning borderline Medium slots into High congestion.", GREEN)

    # Slide 6: Models Evaluated
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "Models Evaluated: Baseline to Neural Network",
               "Four course classifiers compared fairly using 5-fold Cross-Validation")
    add_bullets(s6, 0.7, 1.65, 11.8, 5.0, [
        ("Logistic Regression (Linear Baseline)", "Fast and simple, but misses conditional combinations like Event × Saturday."),
        ("Random Forest (Bagged Trees)", "Captures non-linear rules, but probability estimates are less calibrated."),
        ("MLP Neural Network (Module IX)", "2-layer neural network; flexible, but higher variance on 800 tabular rows."),
        ("Gradient Boosting (Selected Winner)", "Builds shallow trees sequentially to fix prior errors — captures interactions cleanly with top accuracy and best-calibrated probabilities."),
    ], font_size=16)

    # Slide 7: Model Comparison Results
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "Model Comparison Results",
               "Gradient Boosting leads on Accuracy, Macro F1, and Probability Calibration")
    s7.shapes.add_picture(os.path.join(BASE_DIR, "assets", "model_comparison_chart.png"),
                          Inches(0.6), Inches(1.6), width=Inches(7.3))
    add_card(s7, 8.2, 1.65, 4.5, 4.7, "Winner: Gradient Boosting",
             "• CV Macro F1: 0.8006 (Highest)\n"
             "• Test Accuracy: 81.9% (Highest)\n"
             "• Test Macro F1: 0.8218 (Highest)\n"
             "• Test Log Loss: 0.4884 (Best calibration)\n\n"
             "Outperforms Logistic Regression (80.0%), Random Forest (81.3%), and MLP Neural Network (78.1%).", TEAL)

    # Slide 8: Calibration & Confusion Matrix
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "Reliable Probabilities & Error Profile",
               "Why probability calibration protects the canteen against costly surprises")
    s8.shapes.add_picture(os.path.join(BASE_DIR, "assets", "confusion_matrix.png"),
                          Inches(0.7), Inches(1.65), width=Inches(5.6))
    add_bullets(s8, 6.7, 1.75, 5.9, 4.8, [
        ("Balanced Per-Class F1", "Low = 0.87, Medium = 0.78, High = 0.82 on the 160-slot test set."),
        ("Asymmetric Staffing Cost", "Missing a High rush costs ~₹2,500 in delays/lost sales vs. ~₹900 for over-prepping."),
        ("Smart Threshold Rule", "Because probabilities are well-calibrated, managers can call standby staff whenever P(High) ≥ 35%."),
    ], font_size=15)

    # Slide 9: Live Streamlit Web App
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "Live Decision Tool: Streamlit Web App",
               "Accessible from any laptop or mobile browser on Streamlit Community Cloud")
    add_card(s9, 0.7, 1.65, 3.8, 4.6, "Sidebar Inputs",
             "• Half-Hour Slot (08:00–16:00)\n• Weekday (Mon–Sat)\n• Exam Week Toggle\n• Campus Event Toggle\n• Weather (Sunny/Cloudy/Rainy)", NAVY)
    add_card(s9, 4.75, 1.65, 3.8, 4.6, "Instant Forecast & Action",
             "• Color-coded Rush Badge\n• 3-Class Probability Bar Chart\n• Recommended Staff Count\n• Food Batch Prep Guidance", TEAL)
    add_card(s9, 8.8, 1.65, 3.8, 4.6, "Full-Day Plan & About",
             "• 16-slot daily forecast table for shift planning\n• About page with CV evidence & model transparency", GREEN)

    # Slide 10: Risks & Safeguards
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "Risks & Safeguards",
               "Keeping the predictor safe, fair, and accurate over future semesters")
    add_bullets(s10, 0.7, 1.65, 11.8, 5.0, [
        ("Over-Reliance / Misuse", "Mitigation: Show probabilities alongside labels; keep human manager override for surprise holidays or outages."),
        ("Borderline Medium Slots", "Mitigation: Display full 3-class probability bars so 50/50 slots trigger flexible buffer stock."),
        ("Semester Timetable Drift", "Mitigation: Retrain at the end of each semester on real POS logs using time-aware rolling validation."),
        ("Environment Mismatch", "Mitigation: Pin exact library versions in requirements.txt and bundle preprocessing inside a single Joblib pipeline."),
    ], font_size=15.5)

    # Slide 11: Final Recommendation & Next Steps
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "Final Recommendation & Next Steps",
               "Ready for immediate pilot deployment on Streamlit Community Cloud")
    add_card(s11, 0.7, 1.7, 11.9, 1.7, "Recommendation",
             "Adopt the Gradient Boosting Rush-Hour Predictor as the canteen's daily morning planning tool, using calibrated "
             "High-rush probabilities (≥ 35%) to trigger standby counter staffing.", NAVY)
    add_card(s11, 0.7, 3.7, 3.8, 2.7, "Weeks 1–2: Pilot",
             "Push repo to GitHub, deploy on Streamlit Cloud, and gather daily supervisor feedback.", TEAL)
    add_card(s11, 4.75, 3.7, 3.8, 2.7, "Weeks 3–6: Log Data",
             "Record actual half-hour POS bill counts alongside model forecasts.", GREEN)
    add_card(s11, 8.8, 3.7, 3.8, 2.7, "End of Term: Retrain",
             "Retrain on real campus POS data with time-aware validation to cut waste by ~15%.", AMBER)

    prs.save(OUT_PPTX)
    print(f"Generated PPTX: {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
