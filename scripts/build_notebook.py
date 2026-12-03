"""Build and execute canteen_rush_analysis.ipynb."""
import nbformat as nbf
import os

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell(
    "# Campus Canteen Rush-Hour Predictor — Model Comparison & Training\n"
    "**Case Study No. 120 | Module IX – Neural Networks & Model Deployment Basics (CO5)**\n\n"
    "This notebook:\n"
    "1. Loads the synthetic 800-slot campus canteen dataset (`data/canteen_rush_800.csv`).\n"
    "2. Performs exploratory data analysis (EDA) across half-hour slots, weekdays, exam weeks, events, and weather.\n"
    "3. Trains and compares four Scikit-Learn classifiers (`LogisticRegression`, `RandomForestClassifier`, `GradientBoostingClassifier`, and `MLPClassifier`) using 5-fold Stratified Cross-Validation and an 80/20 holdout test set.\n"
    "4. Evaluates both classification performance (Accuracy, Macro F1) and probability calibration (Log Loss).\n"
    "5. Exports the winning pipeline (`GradientBoostingClassifier`) via `joblib` for Streamlit deployment."
))

cells.append(nbf.v4.new_code_cell(
    "import json\n"
    "import joblib\n"
    "import numpy as np\n"
    "import pandas as pd\n"
    "import matplotlib.pyplot as plt\n"
    "import seaborn as sns\n\n"
    "from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split\n"
    "from sklearn.compose import ColumnTransformer\n"
    "from sklearn.preprocessing import OneHotEncoder, StandardScaler\n"
    "from sklearn.pipeline import Pipeline\n"
    "from sklearn.linear_model import LogisticRegression\n"
    "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n"
    "from sklearn.neural_network import MLPClassifier\n"
    "from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score, log_loss\n\n"
    "SEED = 42\n"
    "sns.set_theme(style='whitegrid')\n"
    "df = pd.read_csv('data/canteen_rush_800.csv')\n"
    "print(f'Dataset shape: {df.shape}')\n"
    "df.head(10)"
))

cells.append(nbf.v4.new_code_cell(
    "print('Missing values per column:\\n', df.isna().sum())\n"
    "print('\\nClass distribution:')\n"
    "display(df['rush_level'].value_counts().to_frame('Count').assign(Proportion=lambda x: (x['Count']/len(df)).round(3)))"
))

cells.append(nbf.v4.new_code_cell(
    "fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))\n"
    "slot_order = sorted(df['slot'].unique())\n"
    "ct_slot = pd.crosstab(df['slot'], df['rush_level'])[['Low', 'Medium', 'High']].loc[slot_order]\n"
    "ct_slot.plot(kind='bar', stacked=True, color=['#2ecc71', '#f39c12', '#e74c3c'], ax=axes[0])\n"
    "axes[0].set_title('Rush Distribution by Half-Hour Slot')\n"
    "axes[0].set_xlabel('Time Slot')\n"
    "axes[0].set_ylabel('Count')\n"
    "axes[0].tick_params(axis='x', rotation=45)\n\n"
    "ct_weather = pd.crosstab(df['weather'], df['rush_level'], normalize='index')[['Low', 'Medium', 'High']]\n"
    "ct_weather.plot(kind='bar', stacked=True, color=['#2ecc71', '#f39c12', '#e74c3c'], ax=axes[1])\n"
    "axes[1].set_title('Rush Proportion by Weather')\n"
    "axes[1].set_xlabel('Weather')\n"
    "axes[1].set_ylabel('Proportion')\n"
    "axes[1].tick_params(axis='x', rotation=0)\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

cells.append(nbf.v4.new_code_cell(
    "X = df[['slot', 'weekday', 'exam_week', 'event_flag', 'weather']]\n"
    "y = df['rush_level']\n\n"
    "X_train, X_test, y_train, y_test = train_test_split(\n"
    "    X, y, test_size=0.20, random_state=SEED, stratify=y\n"
    ")\n\n"
    "cat_cols = ['slot', 'weekday', 'weather']\n"
    "num_cols = ['exam_week', 'event_flag']\n\n"
    "preprocessor = ColumnTransformer(\n"
    "    transformers=[\n"
    "        ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), cat_cols),\n"
    "        ('num', StandardScaler(), num_cols),\n"
    "    ]\n"
    ")\n\n"
    "models = {\n"
    "    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=SEED),\n"
    "    'Random Forest': RandomForestClassifier(n_estimators=200, max_depth=10, random_state=SEED),\n"
    "    'Gradient Boosting': GradientBoostingClassifier(n_estimators=150, learning_rate=0.08, max_depth=3, random_state=SEED),\n"
    "    'MLP Neural Network': MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, early_stopping=True, random_state=SEED),\n"
    "}\n\n"
    "cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)\n"
    "scoring = {'accuracy': 'accuracy', 'f1_macro': 'f1_macro', 'neg_log_loss': 'neg_log_loss'}\n\n"
    "results = []\n"
    "fitted_pipes = {}\n"
    "for name, clf in models.items():\n"
    "    pipe = Pipeline([('prep', preprocessor), ('clf', clf)])\n"
    "    cv_res = cross_validate(pipe, X_train, y_train, cv=cv, scoring=scoring)\n"
    "    pipe.fit(X_train, y_train)\n"
    "    y_pred = pipe.predict(X_test)\n"
    "    y_prob = pipe.predict_proba(X_test)\n"
    "    results.append({\n"
    "        'Model': name,\n"
    "        'CV Accuracy': round(cv_res['test_accuracy'].mean(), 4),\n"
    "        'CV Acc Std': round(cv_res['test_accuracy'].std(), 4),\n"
    "        'CV Macro F1': round(cv_res['test_f1_macro'].mean(), 4),\n"
    "        'CV Log Loss': round(-cv_res['test_neg_log_loss'].mean(), 4),\n"
    "        'Test Accuracy': round(accuracy_score(y_test, y_pred), 4),\n"
    "        'Test Macro F1': round(f1_score(y_test, y_pred, average='macro'), 4),\n"
    "        'Test Log Loss': round(log_loss(y_test, y_prob, labels=pipe.classes_), 4),\n"
    "    })\n"
    "    fitted_pipes[name] = pipe\n\n"
    "res_df = pd.DataFrame(results).sort_values('CV Macro F1', ascending=False).reset_index(drop=True)\n"
    "display(res_df)"
))

cells.append(nbf.v4.new_code_cell(
    "best_name = res_df.iloc[0]['Model']\n"
    "best_pipe = fitted_pipes[best_name]\n"
    "print(f'Selected Best Model: {best_name}\\n')\n"
    "print(classification_report(y_test, best_pipe.predict(X_test)))\n\n"
    "labels_order = ['Low', 'Medium', 'High']\n"
    "cm = confusion_matrix(y_test, best_pipe.predict(X_test), labels=labels_order)\n"
    "plt.figure(figsize=(5, 4))\n"
    "sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels_order, yticklabels=labels_order)\n"
    "plt.title(f'Confusion Matrix — {best_name}')\n"
    "plt.xlabel('Predicted')\n"
    "plt.ylabel('Actual')\n"
    "plt.tight_layout()\n"
    "plt.show()"
))

cells.append(nbf.v4.new_code_cell(
    "# Retrain winning pipeline on full 800-row dataset and save with joblib\n"
    "prod_pipe = Pipeline([('prep', preprocessor), ('clf', models[best_name])])\n"
    "prod_pipe.fit(X, y)\n"
    "joblib.dump(prod_pipe, 'model/canteen_rush_pipeline.joblib')\n"
    "print('Saved production pipeline to model/canteen_rush_pipeline.joblib')"
))

nb['cells'] = cells
out_path = "/Users/ayushparate/Desktop/ML Case study/canteen_rush_analysis.ipynb"
with open(out_path, "w") as f:
    nbf.write(nb, f)
print("Wrote", out_path)
