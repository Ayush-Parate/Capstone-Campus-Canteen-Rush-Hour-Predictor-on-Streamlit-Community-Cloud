# Campus Canteen Rush-Hour Predictor

**Case Study No. 120 | B.Tech CSE (2025–29) Semester III — Machine Learning Fundamentals (Module IX / CO5)**

A machine learning web application that predicts whether a half-hour campus canteen slot (`08:00–16:00`) will experience **Low**, **Medium**, or **High** rush, helping canteen supervisors plan counter staffing and food batch preparation.

---

## Repository Structure

```text
├── app.py                                           # Streamlit web app (Predictor + About page)
├── canteen_rush_analysis.ipynb                      # Executed Jupyter Notebook (EDA, CV comparison, export)
├── requirements.txt                                 # Exact pinned library versions for Streamlit Cloud
├── data/
│   └── canteen_rush_800.csv                         # Synthetic 800-slot dataset (50 days × 16 slots)
├── model/
│   └── canteen_rush_pipeline.joblib                 # Serialized Scikit-Learn Pipeline (Gradient Boosting)
├── assets/                                          # High-res charts & metrics summary
├── Campus_Canteen_Rush_Predictor_Solution_Report.pdf # 8-page Solution Report
├── Campus_Canteen_Rush_Predictor_Presentation.pptx   # 11-slide Executive Presentation
└── Deployment_Short_Report.md                       # 1-page deployment steps & issues faced
```

---

## Model Comparison Summary (5-Fold Stratified CV & 20% Holdout Test)

| Model | CV Accuracy (± Std) | CV Macro F1 | CV Log Loss | Test Accuracy | Test Macro F1 | Test Log Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gradient Boosting (Selected)** | **0.7969 (± 0.0383)** | **0.8006** | **0.5182** | **0.8187** | **0.8218** | **0.4884** |
| Random Forest | 0.7891 (± 0.0305) | 0.7915 | 0.6062 | 0.8125 | 0.8155 | 0.5797 |
| Logistic Regression | 0.7812 (± 0.0280) | 0.7843 | 0.5205 | 0.8000 | 0.8040 | 0.5155 |
| MLP Neural Network | 0.7797 (± 0.0472) | 0.7827 | 0.5910 | 0.7812 | 0.7838 | 0.6810 |

**Why Gradient Boosting?** It achieves the highest Macro F1 (`0.8006` CV / `0.8218` Test) and lowest Log Loss (`0.5182` CV / `0.4884` Test), capturing non-linear interactions (*Exam Week × Time Slot*, *Campus Event × Saturday*, *Rainy × Midday*) with the best-calibrated probabilities.

---

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## Deploy to Streamlit Community Cloud

1. Push this repository to a public GitHub repository (`git init && git add . && git commit -m "Initial commit"`).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, select your repository and branch (`main`), and set **Main file path** to `app.py`.
4. Click **Deploy!** — Streamlit Cloud will install the exact versions in `requirements.txt` and launch the public URL.

---

## Post-Deployment Checklist

- [ ] Public URL opens without `ModuleNotFoundError` or `joblib` version mismatch warnings.
- [ ] Sidebar inputs (`Half-Hour Slot`, `Weekday`, `Exam Week`, `Campus Event Today`, `Weather`) update predictions and 3-class probabilities dynamically.
- [ ] Full-day 16-slot forecast table renders cleanly on both desktop and mobile viewports.
- [ ] `About` page displays the CV model comparison table and justification.
- [ ] Capture laptop and mobile screenshots of the live URL for demo evidence.
