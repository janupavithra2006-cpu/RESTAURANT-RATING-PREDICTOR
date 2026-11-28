# 🍽️ Restaurant Rating Predictor (Web Application & ML Model)

A machine learning web application built with **Streamlit** and **Scikit-learn** to predict restaurant ratings based on dining attributes, geographic location, pricing, cuisine offerings, and customer review volume.

---

## 📌 Project Overview
This project takes the trained **Random Forest Regressor** pipeline developed in `task1_predict_ratings.py` for the Cognifyz Machine Learning Internship and turns it into an interactive web dashboard.

The application reuses the **exact same pre-fitted preprocessing pipeline and trained Random Forest model** (`restaurant_model.pkl`) without retraining or modifying any model logic inside the web app.

---

## 🚀 Features

### 1. 📊 Overview Dashboard
- High-level metrics on the dataset ($9,551$ restaurants, rated vs. unrated breakdown, average ratings).
- Real evaluation metrics from the test split (**MAE: 0.244**, **RMSE: 0.329**, **R²: 0.649**).
- Interactive distribution histogram of customer ratings using Plotly.

### 2. 🔍 Feature 1: Existing Restaurant Comparison
- Search any restaurant from the original `Dataset .csv` by name.
- Handles duplicate names by displaying `(Locality, City)` identifiers.
- Extracts the restaurant's **Actual Rating** directly from the dataset.
- Feeds its operational features through the saved Random Forest pipeline to generate the **Predicted Rating**.
- Calculates and visualizes the **Absolute Error** ($|\text{Actual} - \text{Predicted}|$) with interactive bar charts.
- Appropriately flags restaurants with $0.0$ ratings ("Not rated" with 0 votes).

### 3. ✨ Feature 2: New Restaurant Prediction
- Clean web form to input custom restaurant specifications:
  - Location: Country Code, City, Latitude, Longitude, Locality.
  - Cuisines: Primary Cuisine, Number of Cuisines Offered.
  - Pricing: Average Cost for Two, Price Range (1–4), Currency.
  - Customer Volume: Total review votes count.
  - Services: Table booking, Online delivery, Delivering now.
- Directly applies the exact feature engineering logic (`Primary_Cuisine`, `Num_Cuisines`, `Locality_Cleaned`) and passes features to `restaurant_model.pkl`.
- Displays the predicted rating on an interactive gauge meter (1.0 to 5.0 stars) with categorization badges (Excellent, Good, Average, Poor).

### 4. 📈 Model Insights & Feature Importance
- Interactive display of the top 15 most influential features computed during model training.
- Plain-language takeaways showing why `Votes` ($\approx 55.4\%$) and geographical coordinates ($\approx 19.3\%$) drive rating predictions.

---

## 📂 Project Structure

```text
machine learning/
├── task1_predict_ratings.py     # ML training script, evaluation & model export
├── app.py                       # Streamlit web application
├── Dataset .csv                 # Original raw restaurant dataset
├── restaurant_model.pkl         # Saved fitted Random Forest pipeline (ColumnTransformer + RF)
├── restaurant_data.pkl          # Saved lookup table, vocabularies & evaluation stats
├── task1_feature_importance.png # Feature importance chart (300 DPI)
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation & execution guide
```

---

## 🛠️ Technologies Used
- **Python 3.12**
- **Streamlit**: Web interface & dashboard layout
- **Scikit-learn**: Machine learning model (`RandomForestRegressor`, `ColumnTransformer`, `Pipeline`)
- **Pandas & NumPy**: Data manipulation and feature engineering
- **Joblib**: Model serialization and persistence
- **Plotly**: Interactive comparison charts and rating gauge
- **Matplotlib & Seaborn**: Statistical feature importance visualization

---

## 💻 Step-by-Step Running Instructions (Windows)

### Step 1: Install Required Dependencies
Open PowerShell in the project directory:
```powershell
pip install -r requirements.txt
```
*(Or with your explicit Python path: `& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m pip install -r requirements.txt`)*

### Step 2: Train and Save the Model (If re-training is ever needed)
Run the training script to evaluate the models and export `restaurant_model.pkl` and `restaurant_data.pkl`:
```powershell
python task1_predict_ratings.py
```
*(Or: `& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" task1_predict_ratings.py`)*

### Step 3: Launch the Streamlit Web Application
Run the Streamlit application:
```powershell
streamlit run app.py
```
*(Or: `& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m streamlit run app.py`)*

The app will open automatically in your browser at:
`http://localhost:8501`
