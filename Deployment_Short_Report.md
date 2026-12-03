# Short Deployment Report: Campus Canteen Rush-Hour Predictor

**Case Study No. 120 | Module IX – Neural Networks & Model Deployment Basics (CO5)**

---

## 1. Deployment Architecture & Steps

1. **Pipeline Serialization (`joblib`)**:
   Instead of saving the classifier alone, the entire preprocessing (`ColumnTransformer` with `OneHotEncoder` and `StandardScaler`) and `GradientBoostingClassifier` were bundled into a single `sklearn.pipeline.Pipeline` and exported to `model/canteen_rush_pipeline.joblib`. This guarantees zero train–serve feature skew.
2. **Streamlit Application (`app.py`)**:
   - Uses `@st.cache_resource` to load the `.joblib` pipeline once per server instance.
   - Provides sidebar inputs for `Half-Hour Slot`, `Weekday`, `Exam Week`, `Campus Event Today`, and `Weather`.
   - Displays the predicted rush badge (`Low` / `Medium` / `High`), actionable staffing/prep guidance, 3-class probabilities, a 16-slot full-day forecast table, and an `About` page with CV evidence.
3. **Dependency Pinning (`requirements.txt`)**:
   Exact versions used during training (`streamlit==1.68.0`, `scikit-learn==1.9.1`, `pandas==3.1.2`, `numpy==2.5.5`, `joblib==1.6.0`, `matplotlib==3.11.2`, `seaborn==0.13.2`) are pinned to prevent `scikit-learn` pickle/joblib incompatibility on Streamlit Community Cloud.
4. **Local Verification**:
   Verified end-to-end using Streamlit's `AppTest` framework across both pages (`Rush Predictor` and `About`) and interactive widget state changes, passing with zero exceptions and zero deprecation warnings.
5. **Cloud Deployment (GitHub → Streamlit Community Cloud)**:
   Push repository to GitHub (excluding `.venv/` via `.gitignore`), connect to `share.streamlit.io`, select `app.py` as the entry point, and deploy.

---

## 2. Problems Faced & Resolutions

| Problem Faced | Root Cause | Resolution |
| :--- | :--- | :--- |
| **Python 3.15 Wheel Gaps** | System default Python 3.15.2 lacked prebuilt wheels for scientific ML libraries. | Created a dedicated Python 3.12.16 virtual environment (`.venv`) for clean, reproducible builds. |
| **Streamlit Deprecation Warnings** | `use_container_width=True` in `st.dataframe` triggered deprecation warnings in Streamlit 1.68.0. | Updated all `st.dataframe` calls to `width="stretch"` and re-verified with `AppTest`. |
| **Probability Calibration Risk** | Random Forest & MLP showed higher Log Loss (`0.5797` and `0.6810` on test), making confidence thresholds noisy. | Selected `GradientBoostingClassifier` (`0.4884` Test Log Loss) so displayed probabilities reliably support staffing thresholds. |
| **Train–Serve Feature Skew** | Separate encoders risk column-order mismatches when deployed. | Wrapped `ColumnTransformer` + model inside a single `Pipeline` before `joblib.dump`. |

---

## 3. Post-Deployment Checklist

- [x] `app.py` verified locally via `AppTest` with zero errors or warnings.
- [x] `requirements.txt` pinned to exact tested versions.
- [x] `.gitignore` configured to exclude `.venv/` and cache files.
- [ ] Push to GitHub and deploy on Streamlit Community Cloud (`share.streamlit.io`).
- [ ] Verify public URL on laptop and mobile browser and capture demo screenshots.
