import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Campus Canteen Rush Predictor",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

SLOTS = [
    "08:00-08:30", "08:30-09:00", "09:00-09:30", "09:30-10:00",
    "10:00-10:30", "10:30-11:00", "11:00-11:30", "11:30-12:00",
    "12:00-12:30", "12:30-13:00", "13:00-13:30", "13:30-14:00",
    "14:00-14:30", "14:30-15:00", "15:00-15:30", "15:30-16:00",
]
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
WEATHER_OPTIONS = ["Sunny", "Cloudy", "Rainy"]

RECOMMENDATIONS = {
    "Low": {
        "color": "#1e8449",
        "bg": "#eafaf1",
        "staff": "2 Staff (1 Counter + 1 Kitchen)",
        "prep": "Standard base prep; focus on beverages & light snacks.",
    },
    "Medium": {
        "color": "#b9770e",
        "bg": "#fef9e7",
        "staff": "3 Staff (2 Counters + 1 Kitchen)",
        "prep": "Moderate batch prep; keep backup trays ready for quick refill.",
    },
    "High": {
        "color": "#c0392b",
        "bg": "#fdedec",
        "staff": "4–5 Staff (All 3 Counters + 2 Kitchen)",
        "prep": "Peak-volume prep (+40% batch); pre-pack popular combos to cut queue time.",
    },
}


@st.cache_resource
def load_model():
    model_path = os.path.join(os.path.dirname(__file__), "model", "canteen_rush_pipeline.joblib")
    return joblib.load(model_path)


model = load_model()

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Rush Predictor", "About"], label_visibility="collapsed")
st.sidebar.divider()

if page == "Rush Predictor":
    st.sidebar.subheader("Slot Conditions")
    selected_slot = st.sidebar.selectbox("Half-Hour Slot", SLOTS, index=9)
    selected_weekday = st.sidebar.selectbox("Weekday", WEEKDAYS, index=1)
    exam_week = st.sidebar.checkbox("Exam Week", value=False)
    event_flag = st.sidebar.checkbox("Campus Event Today", value=False)
    selected_weather = st.sidebar.selectbox("Weather", WEATHER_OPTIONS, index=0)

    st.title("🍽️ Campus Canteen Rush-Hour Predictor")
    st.caption("Forecast half-hour canteen congestion (Low / Medium / High) to plan staffing and food preparation.")

    input_df = pd.DataFrame([{
        "slot": selected_slot,
        "weekday": selected_weekday,
        "exam_week": int(exam_week),
        "event_flag": int(event_flag),
        "weather": selected_weather,
    }])

    pred_class = model.predict(input_df)[0]
    probs = model.predict_proba(input_df)[0]
    class_probs = dict(zip(model.classes_, probs))
    ordered_probs = {lvl: float(class_probs.get(lvl, 0.0)) for lvl in ["Low", "Medium", "High"]}
    rec = RECOMMENDATIONS[pred_class]

    col1, col2 = st.columns([1.15, 1])

    with col1:
        st.markdown(
            f"""
            <div style="padding: 1.25rem; border-radius: 12px; background-color: {rec['bg']}; border-left: 6px solid {rec['color']};">
                <div style="font-size: 0.9rem; color: #555;">Predicted Rush Level ({selected_slot}, {selected_weekday})</div>
                <div style="font-size: 2.2rem; font-weight: 700; color: {rec['color']}; margin: 0.2rem 0;">{pred_class} Rush</div>
                <div style="font-size: 0.95rem; color: #222; margin-top: 0.5rem;"><strong>Staffing:</strong> {rec['staff']}</div>
                <div style="font-size: 0.95rem; color: #222; margin-top: 0.25rem;"><strong>Food Prep:</strong> {rec['prep']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.subheader("Prediction Probabilities")
        prob_df = pd.DataFrame({
            "Rush Level": ["Low", "Medium", "High"],
            "Probability": [ordered_probs["Low"], ordered_probs["Medium"], ordered_probs["High"]],
        })
        m1, m2, m3 = st.columns(3)
        m1.metric("Low", f"{ordered_probs['Low']*100:.1f}%")
        m2.metric("Medium", f"{ordered_probs['Medium']*100:.1f}%")
        m3.metric("High", f"{ordered_probs['High']*100:.1f}%")
        st.bar_chart(prob_df.set_index("Rush Level"), height=170)

    st.divider()
    st.subheader(f"Full-Day Rush Forecast — {selected_weekday} ({selected_weather})")
    day_df = pd.DataFrame([
        {
            "slot": s,
            "weekday": selected_weekday,
            "exam_week": int(exam_week),
            "event_flag": int(event_flag),
            "weather": selected_weather,
        }
        for s in SLOTS
    ])
    day_preds = model.predict(day_df)
    day_probs = model.predict_proba(day_df)
    idx_high = list(model.classes_).index("High")
    idx_med = list(model.classes_).index("Medium")
    idx_low = list(model.classes_).index("Low")

    forecast_df = pd.DataFrame({
        "Slot": SLOTS,
        "Predicted Rush": day_preds,
        "Low (%)": (day_probs[:, idx_low] * 100).round(1),
        "Medium (%)": (day_probs[:, idx_med] * 100).round(1),
        "High (%)": (day_probs[:, idx_high] * 100).round(1),
    })
    st.dataframe(forecast_df, width="stretch", hide_index=True)

else:
    st.title("ℹ️ About This Project")
    st.markdown(
        """
        ### Problem Statement
        College canteens experience sharp, non-uniform demand spikes driven by class schedules, lunch breaks,
        exam weeks, campus events, and weather. This tool predicts whether any half-hour slot (`08:00–16:00`)
        will experience **Low**, **Medium**, or **High** rush so managers can optimize staffing and food preparation.

        ### Model Selection & Cross-Validation Evidence
        Four Scikit-Learn classifiers were trained on a synthetic 800-slot dataset (`50 days × 16 slots/day`)
        and evaluated using **5-fold Stratified Cross-Validation** and a **20% holdout test set**:
        """
    )
    comp_path = os.path.join(os.path.dirname(__file__), "assets", "model_comparison.csv")
    if os.path.exists(comp_path):
        st.dataframe(pd.read_csv(comp_path), width="stretch", hide_index=True)

    st.markdown(
        """
        **Why Gradient Boosting?**
        - **Highest Macro F1 (`0.8006` CV / `0.8218` Test)** and **lowest Log Loss (`0.5182` CV / `0.4884` Test)**,
          meaning its predicted class probabilities are the most reliable for staffing decisions.
        - Captures non-linear feature interactions (e.g., *Exam Week × Morning/Afternoon coffee spike*,
          *Saturday × Campus Event*, *Rainy × Midday indoor crowding*) that linear models miss, while avoiding
          the higher variance of an MLP Neural Network on 800 tabular rows.

        ### Tech Stack
        - **ML Pipeline:** `scikit-learn==1.9.1`, `joblib==1.6.0`
        - **Data:** `pandas==3.1.2`, `numpy==2.5.5`
        - **Web App:** `streamlit==1.68.0`
        """
    )
