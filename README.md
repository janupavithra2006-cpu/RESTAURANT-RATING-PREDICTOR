# 🍽️ Restaurant Rating Predictor (Two-Mode Architecture & ML Web App)

A machine learning web application and production-grade pipeline built to predict restaurant ratings based on dining attributes, geographic location, pricing, cuisine offerings, services, and customer feedback.

---

## 📌 Project Overview
This project delivers a **Two-Mode Architecture** designed to address realistic prediction scenarios:

1. **Mode 1: Established Restaurant Model (With Votes & Engagement Metrics)**
   - Designed for existing restaurants with customer feedback.
   - Leverages `Log_Votes` and `Price_Votes_Interaction` alongside geographical and service features.
   - **Ensemble Model:** Voting Regressor (`XGBoost` + `LightGBM` + `Gradient Boosting`).
   - **Test Metrics:** $R^2 \approx 0.6654$, $\text{MAE} \approx 0.2398$, $\text{RMSE} \approx 0.3217$.

2. **Mode 2: Pre-Launch / New Restaurant Predictor (Without Votes)**
   - Eliminates hypothetical vote assumptions for newly opening restaurants.
   - Evaluates pure operational attributes: Location, Cuisines, Cost for Two, Table Booking, Online Delivery, and Price Range.
   - **Test Metrics:** $R^2 \approx 0.5587$, $\text{MAE} \approx 0.2890$, $\text{RMSE} \approx 0.3694$.

3. **Live SHAP Feature Explainability**:
   - Integrated TreeExplainer calculating genuine feature contributions (Location, Cuisine, Pricing, Service) for each prediction.

---

## 🚀 Interactive Web Applications

The project includes two interfaces:
- **Two-Mode Web App (Primary / Recommended):** Built with **Flask** (`server.py`), featuring a 7-second cinematic intro, executive dashboard, dual-mode prediction forms, and live SHAP factor breakdowns.
- **Streamlit Luxury Dashboard (`app.py`):** Interactive Streamlit dashboard with comparison charts and rating gauges.

---

## 📂 Project Structure

```text
├── server.py                        # Flask Two-Mode Web Application & SHAP Engine
├── templates/
│   └── index.html                   # Cinematic Two-Mode Web UI Template
├── static/
│   ├── style.css                    # Luxury dark-themed CSS
│   └── script.js                    # Dynamic AJAX, tabs & SHAP visualization
├── app.py                           # Streamlit Luxury Edition Web Application
├── train_dual_modes.py              # Dual-model training (Mode 1 & Mode 2 pipelines)
├── train_advanced.py                # Multi-model benchmarking (RF, XGB, LGBM, CatBoost)
├── task1_predict_ratings.py         # Original task script & comparative evaluation
├── validate_report.py               # Generates statistical validation diagnostic report
├── deep_diagnostic.py               # In-depth residual analysis & error distribution
├── Dataset .csv                     # Zomato Restaurant Dataset (9,551 records)
├── restaurant_model_with_votes.pkl  # Serialized Mode 1 Model (Voting Ensemble)
├── restaurant_model_without_votes.pkl # Serialized Mode 2 Model (Voting Ensemble)
├── restaurant_model.pkl             # Serialized best standalone model pipeline
├── restaurant_data.pkl              # Metadata, vocabulary lookup & evaluation bundle
├── validation_results_report.png    # Validation diagnostic visualization
├── deep_diagnostic_analysis.png     # Residual distribution & diagnostic plot
├── task1_feature_importance.png     # Feature importance visualization
├── requirements.txt                 # Project dependencies
└── README.md                        # Documentation and execution instructions
```

---

## 🛠️ Prerequisites & Installation

### Recommended Environment: Python 3.10 - 3.12
> **Note for Windows Users:** LightGBM, XGBoost, and SHAP provide pre-compiled wheels for Python 3.10 – 3.12. If you have multiple Python versions installed, use your Python 3.12 executable.

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```
*(If targeting Python 3.12 explicitly: `& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m pip install -r requirements.txt`)*

---

## 💻 How to Run the Applications & Scripts

### 🚀 Option A: One-Click Launch (Easiest)
Simply double-click the included batch launcher files:
- **`run_server.bat`**: Launches the primary Two-Mode Flask Web App on `http://127.0.0.1:5000`
- **`run_streamlit.bat`**: Launches the Streamlit Luxury App on `http://localhost:8501`

---

### 💻 Option B: Terminal / PowerShell Commands

> **Important:** Your machine has both **Python 3.14** and **Python 3.12** installed. Machine learning libraries (`shap`, `xgboost`, `lightgbm`) require **Python 3.12** (`C:\Users\janup\AppData\Local\Programs\Python\Python312\python.exe`). Running bare `python` defaults to Python 3.14 on system PATH.

#### 1. Run the Primary Two-Mode Web App (Flask + SHAP)
```powershell
& "C:\Users\janup\AppData\Local\Programs\Python\Python312\python.exe" server.py
```
*Or using the Windows launcher:*
```powershell
.\run_server.bat
```
Then open your browser at **http://127.0.0.1:5000**

#### 2. Run the Streamlit Luxury App
```powershell
& "C:\Users\janup\AppData\Local\Programs\Python\Python312\python.exe" -m streamlit run app.py
```
*Or using the Windows launcher:*
```powershell
.\run_streamlit.bat
```
Then open your browser at **http://localhost:8501**

---

## 🔬 Model Training & Analysis Scripts

All training and evaluation scripts can be executed directly from the terminal without errors:

| Script | Purpose | Command |
|---|---|---|
| **Dual Mode Training** | Trains Mode 1 & Mode 2 ensemble pipelines and exports models | `python train_dual_modes.py` |
| **Model Benchmarking** | Benchmarks XGBoost, LightGBM, CatBoost, and Random Forest | `python train_advanced.py` |
| **Task 1 Baseline** | Runs baseline regression models and feature importance plot | `python task1_predict_ratings.py` |
| **Validation Report** | Generates detailed evaluation metrics across rating brackets | `python validate_report.py` |
| **Deep Diagnostic** | Produces residual analysis and variance stability charts | `python deep_diagnostic.py` |
