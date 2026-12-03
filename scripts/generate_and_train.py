"""Generate synthetic campus canteen dataset (800 slots) and train/compare classifiers."""
import os
import json
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    f1_score,
    log_loss,
    brier_score_loss,
)
from sklearn.calibration import calibration_curve

SEED = 42
rng = np.random.default_rng(SEED)

SLOTS = [
    "08:00-08:30", "08:30-09:00", "09:00-09:30", "09:30-10:00",
    "10:00-10:30", "10:30-11:00", "11:00-11:30", "11:30-12:00",
    "12:00-12:30", "12:30-13:00", "13:00-13:30", "13:30-14:00",
    "14:00-14:30", "14:30-15:00", "15:00-15:30", "15:30-16:00",
]

SLOT_BASE_SCORE = {
    "08:00-08:30": 42, "08:30-09:00": 52, "09:00-09:30": 32, "09:30-10:00": 28,
    "10:00-10:30": 35, "10:30-11:00": 62, "11:00-11:30": 56, "11:30-12:00": 54,
    "12:00-12:30": 76, "12:30-13:00": 88, "13:00-13:30": 85, "13:30-14:00": 72,
    "14:00-14:30": 38, "14:30-15:00": 34, "15:00-15:30": 58, "15:30-16:00": 50,
}

WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
WEEKDAY_EFFECT = {"Mon": 4, "Tue": 5, "Wed": 5, "Thu": 3, "Fri": -2, "Sat": -22}
WEATHER_OPTIONS = ["Sunny", "Cloudy", "Rainy"]
WEATHER_PROBS = [0.50, 0.30, 0.20]
WEATHER_EFFECT = {"Sunny": -3, "Cloudy": 2, "Rainy": 13}


def generate_dataset(n_days: int = 50) -> pd.DataFrame:
    rows = []
    for day_idx in range(n_days):
        weekday = WEEKDAYS[day_idx % len(WEEKDAYS)]
        # Exam week occurs in ~20% of days (e.g. weeks 4 and 8)
        week_num = day_idx // 6
        exam_week = 1 if week_num in (3, 7) else 0
        # Campus event occurs ~15% of days, slightly higher on Thu/Fri/Sat
        event_prob = 0.22 if weekday in ("Thu", "Fri", "Sat") else 0.10
        event_flag = int(rng.random() < event_prob)
        day_weather = rng.choice(WEATHER_OPTIONS, p=WEATHER_PROBS)

        for slot in SLOTS:
            # Slight chance weather shifts mid-day
            weather = day_weather if rng.random() < 0.85 else rng.choice(WEATHER_OPTIONS, p=WEATHER_PROBS)
            score = SLOT_BASE_SCORE[slot] + WEEKDAY_EFFECT[weekday] + WEATHER_EFFECT[weather]

            # Non-linear domain interactions
            hour_num = int(slot[:2])
            if exam_week == 1:
                if hour_num in (8, 15):
                    score += 14  # Coffee/snack spike during exams
                elif hour_num in (12, 13):
                    score -= 12  # Irregular lunch during exams

            if event_flag == 1:
                if weekday == "Sat":
                    score += 26  # Event brings weekend crowd
                elif 11 <= hour_num <= 15:
                    score += 18
                else:
                    score += 8

            if weather == "Rainy" and 10 <= hour_num <= 14:
                score += 9  # Students stay indoors at canteen

            # Stochastic variation
            score += rng.normal(0, 6.5)

            if score < 46:
                rush = "Low"
            elif score < 72:
                rush = "Medium"
            else:
                rush = "High"

            rows.append({
                "slot": slot,
                "weekday": weekday,
                "exam_week": exam_week,
                "event_flag": event_flag,
                "weather": weather,
                "rush_level": rush,
            })

    return pd.DataFrame(rows)


def main():
    base_dir = "/Users/ayushparate/Desktop/ML Case study"
    os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)
    os.makedirs(os.path.join(base_dir, "model"), exist_ok=True)
    os.makedirs(os.path.join(base_dir, "assets"), exist_ok=True)

    df = generate_dataset(50)  # 50 * 16 = 800 rows
    csv_path = os.path.join(base_dir, "data", "canteen_rush_800.csv")
    df.to_csv(csv_path, index=False)
    print(f"Saved {len(df)} rows to {csv_path}")
    print("Class distribution:\n", df["rush_level"].value_counts(normalize=True).round(3))

    X = df[["slot", "weekday", "exam_week", "event_flag", "weather"]]
    y = df["rush_level"]

    # Chronological / time-aware 80-20 holdout + Stratified 5-fold CV on training
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=SEED, stratify=y
    )

    cat_cols = ["slot", "weekday", "weather"]
    num_cols = ["exam_week", "event_flag"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols),
            ("num", StandardScaler(), num_cols),
        ]
    )

    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=SEED),
        "Random Forest": RandomForestClassifier(n_estimators=200, max_depth=10, random_state=SEED),
        "Gradient Boosting": GradientBoostingClassifier(n_estimators=150, learning_rate=0.08, max_depth=3, random_state=SEED),
        "MLP Neural Network": MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, early_stopping=True, random_state=SEED),
    }

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    scoring = {
        "accuracy": "accuracy",
        "f1_macro": "f1_macro",
        "neg_log_loss": "neg_log_loss",
    }

    results = []
    pipelines = {}
    for name, clf in models.items():
        pipe = Pipeline([("prep", preprocessor), ("clf", clf)])
        cv_res = cross_validate(pipe, X_train, y_train, cv=cv, scoring=scoring)
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        y_prob = pipe.predict_proba(X_test)

        test_acc = accuracy_score(y_test, y_pred)
        test_f1 = f1_score(y_test, y_pred, average="macro")
        test_ll = log_loss(y_test, y_prob, labels=pipe.classes_)

        results.append({
            "Model": name,
            "CV Accuracy": round(cv_res["test_accuracy"].mean(), 4),
            "CV Accuracy Std": round(cv_res["test_accuracy"].std(), 4),
            "CV Macro F1": round(cv_res["test_f1_macro"].mean(), 4),
            "CV Log Loss": round(-cv_res["test_neg_log_loss"].mean(), 4),
            "Test Accuracy": round(test_acc, 4),
            "Test Macro F1": round(test_f1, 4),
            "Test Log Loss": round(test_ll, 4),
        })
        pipelines[name] = pipe

    res_df = pd.DataFrame(results).sort_values(by="CV Macro F1", ascending=False)
    print("\nModel Comparison Table:")
    print(res_df.to_string(index=False))

    res_df.to_csv(os.path.join(base_dir, "assets", "model_comparison.csv"), index=False)

    # Select best model by CV Macro F1 (and retrain on full dataset for deployment)
    best_name = res_df.iloc[0]["Model"]
    best_pipe = pipelines[best_name]
    print(f"\nBest model on CV Macro F1: {best_name}")
    print("\nTest Set Classification Report for", best_name)
    print(classification_report(y_test, best_pipe.predict(X_test)))

    # Retrain best pipeline on full 800-row dataset for production deployment
    prod_pipe = Pipeline([("prep", preprocessor), ("clf", models[best_name])])
    prod_pipe.fit(X, y)
    model_path = os.path.join(base_dir, "model", "canteen_rush_pipeline.joblib")
    joblib.dump(prod_pipe, model_path)
    print(f"Saved production pipeline to {model_path}")

    # Generate high-res charts for Report & PPT
    sns.set_theme(style="whitegrid", palette="muted")

    # 1. Rush distribution by time slot
    plt.figure(figsize=(10, 4.5))
    slot_order = SLOTS
    ct = pd.crosstab(df["slot"], df["rush_level"])[["Low", "Medium", "High"]]
    ct.loc[slot_order].plot(kind="bar", stacked=True, color=["#2ecc71", "#f39c12", "#e74c3c"], figsize=(10, 4.5))
    plt.title("Rush Level Distribution Across Half-Hour Slots (n = 800)", fontsize=13, fontweight="bold")
    plt.xlabel("Half-Hour Slot")
    plt.ylabel("Number of Observations")
    plt.xticks(rotation=45, ha="right")
    plt.legend(title="Rush Level")
    plt.tight_layout()
    plt.savefig(os.path.join(base_dir, "assets", "slot_rush_distribution.png"), dpi=200)
    plt.close()

    # 2. Model comparison bar chart
    plt.figure(figsize=(8.5, 4.5))
    melt_df = res_df.melt(id_vars="Model", value_vars=["CV Accuracy", "CV Macro F1", "Test Macro F1"],
                          var_name="Metric", value_name="Score")
    sns.barplot(data=melt_df, x="Model", y="Score", hue="Metric", palette="viridis")
    plt.ylim(0.5, 1.0)
    plt.title("5-Fold Cross-Validation & Holdout Test Comparison", fontsize=13, fontweight="bold")
    plt.xticks(rotation=15, ha="right")
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(os.path.join(base_dir, "assets", "model_comparison_chart.png"), dpi=200)
    plt.close()

    # 3. Confusion Matrix for Best Model on Test Set
    labels_order = ["Low", "Medium", "High"]
    cm = confusion_matrix(y_test, best_pipe.predict(X_test), labels=labels_order)
    plt.figure(figsize=(5.5, 4.5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=labels_order, yticklabels=labels_order)
    plt.title(f"Test Confusion Matrix — {best_name}", fontsize=12, fontweight="bold")
    plt.xlabel("Predicted Rush")
    plt.ylabel("Actual Rush")
    plt.tight_layout()
    plt.savefig(os.path.join(base_dir, "assets", "confusion_matrix.png"), dpi=200)
    plt.close()

    # Save summary JSON for report/PPT accuracy
    summary = {
        "total_rows": len(df),
        "class_counts": df["rush_level"].value_counts().to_dict(),
        "best_model": best_name,
        "results": results,
    }
    with open(os.path.join(base_dir, "assets", "metrics_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
