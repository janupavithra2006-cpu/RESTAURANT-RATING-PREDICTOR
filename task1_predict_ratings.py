"""
Cognifyz Machine Learning Internship
Task 1: Restaurant Rating Prediction & Pipeline Evaluation
Dataset: Dataset .csv

This standalone script performs the complete, rigorous end-to-end Machine Learning pipeline:
1. Data loading, inspection, missing value handling, and cleaning.
2. Prevention of target leakage by dropping non-informative and post-rating proxy columns:
   - 'Rating color', 'Rating text' (direct proxies of target)
   - 'Restaurant ID', 'Restaurant Name', 'Address', 'Locality Verbose'
   - 'Switch to order menu' (single-value zero-variance constant)
3. Domain-specific Feature Engineering:
   - 'Num_Cuisines': Total number of cuisines offered
   - 'Primary_Cuisine': Main culinary specialty (top categories grouped, rare grouped as 'Other')
   - 'Locality_Cleaned': High-frequency dining hub grouping
   - 'Log_Votes': Logarithmic transformation of vote engagement np.log1p(Votes)
4. Rigorous 80/20 train-test split (random_state=42) on rated establishments (N=7,403):
   - Training split: 5,922 restaurants
   - Unseen testing split: 1,481 restaurants
5. Comparative Evaluation across Multiple ML Algorithms:
   - Linear Regression (Baseline)
   - Decision Tree Regressor
   - Random Forest Regressor
   - Gradient Boosting Regressor
6. Dual Pipeline Comparison:
   - Mode 1: With Review Volume (Log_Votes included)
   - Mode 2: Pre-Launch / Inherent Characteristics (Log_Votes excluded)
7. Evaluation metrics reported: MSE, RMSE, MAE, R² Score.
8. Feature Importance Analysis and Visualization saved to 'task1_feature_importance.png'.
9. Verification of Actual vs. Predicted ratings on unseen test data.
"""

import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def load_raw_data(filepath="Dataset .csv"):
    """Load raw dataset with proper column strip and encoding handling."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Dataset file '{filepath}' not found in current directory.")
    df = pd.read_csv(filepath, encoding="utf-8", encoding_errors="replace")
    df.columns = [col.strip().replace("\ufeff", "") for col in df.columns]
    return df


def load_and_preprocess_data(filepath="Dataset .csv"):
    """
    Load data, clean missing values, drop leaking/unhelpful columns,
    and engineer cuisine & geographical features.
    """
    print("=" * 70)
    print("STEP 1: DATA EXPLORATION, CLEANING & TARGET LEAKAGE PREVENTION")
    print("=" * 70)

    df = load_raw_data(filepath)
    print(f"Dataset Loaded Successfully! Raw Shape: {df.shape}")

    # Inspect missing values
    missing = df.isnull().sum()
    missing_cols = missing[missing > 0]
    print("\nMissing Values Found:")
    if len(missing_cols) > 0:
        for col, count in missing_cols.items():
            print(f" - {col}: {count} missing rows ({(count / len(df)) * 100:.2f}%)")
    else:
        print(" - None")

    # Impute missing Cuisines
    df["Cuisines"] = df["Cuisines"].fillna("Unknown")

    # Analyze unrated (zero rating) records
    zero_ratings = (df["Aggregate rating"] == 0).sum()
    print(f"\nZero ('Not rated') count in 'Aggregate rating': {zero_ratings} ({(zero_ratings / len(df)) * 100:.2f}%)")
    print("Note: In the Zomato dataset, 0.0 indicates an unrated restaurant (no reviews), not a genuine zero star rating.")

    # Target leakage & redundant identifiers
    leakage_cols = [
        "Restaurant ID",
        "Restaurant Name",
        "Address",
        "Locality Verbose",
        "Rating color",
        "Rating text",
        "Switch to order menu",
    ]
    cols_to_drop = [c for c in leakage_cols if c in df.columns]
    print(f"\nDropping target-leaking and identifier columns:\n {cols_to_drop}")
    df_cleaned = df.drop(columns=cols_to_drop)

    # Convert binary flags to numeric (1 / 0)
    binary_cols = ["Has Table booking", "Has Online delivery", "Is delivering now"]
    for col in binary_cols:
        if col in df_cleaned.columns:
            df_cleaned[col] = (
                df_cleaned[col].astype(str).str.strip().str.capitalize().map({"Yes": 1, "No": 0}).fillna(0).astype(int)
            )

    # Feature Engineering:
    df_cleaned["Num_Cuisines"] = df_cleaned["Cuisines"].apply(lambda x: len(str(x).split(",")))
    df_cleaned["Primary_Cuisine"] = df_cleaned["Cuisines"].apply(lambda x: str(x).split(",")[0].strip())
    df_cleaned["Log_Votes"] = np.log1p(np.maximum(0, df_cleaned["Votes"]))

    # Group rare categories to prevent high-cardinality dimensionality explosion
    top_cuisines = list(df_cleaned["Primary_Cuisine"].value_counts().nlargest(40).index)
    df_cleaned["Primary_Cuisine"] = df_cleaned["Primary_Cuisine"].apply(lambda x: x if x in top_cuisines else "Other")

    top_localities = list(df_cleaned["Locality"].value_counts().nlargest(50).index)
    df_cleaned["Locality_Cleaned"] = df_cleaned["Locality"].apply(lambda x: x if x in top_localities else "Other")

    df_cleaned = df_cleaned.drop(columns=["Cuisines", "Locality", "Votes"])

    print(f"Preprocessed DataFrame Shape: {df_cleaned.shape}")
    return df_cleaned, top_cuisines, top_localities


def build_pipeline_preprocessor(include_votes=True):
    """
    Constructs a robust ColumnTransformer preprocessor.
    Fitted strictly on training data to prevent data leakage.
    """
    numeric_features = [
        "Country Code",
        "Longitude",
        "Latitude",
        "Average Cost for two",
        "Price range",
        "Num_Cuisines",
        "Has Table booking",
        "Has Online delivery",
        "Is delivering now",
    ]
    if include_votes:
        numeric_features.append("Log_Votes")

    categorical_features = ["City", "Currency", "Primary_Cuisine", "Locality_Cleaned"]

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="constant", fill_value="Other")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ],
        remainder="drop",
    )

    return preprocessor


def train_and_evaluate_models(X_train, X_test, y_train, y_test, include_votes=True, mode_title="Mode 1"):
    """
    Trains and compares multiple regression algorithms on the exact train-test split.
    """
    print("\n" + "=" * 70)
    print(f"STEP: TRAINING & EVALUATING REGRESSION MODELS ({mode_title.upper()})")
    print("=" * 70)
    print(f"Training Instances: {X_train.shape[0]} | Testing Instances: {X_test.shape[0]}")

    preprocessor = build_pipeline_preprocessor(include_votes=include_votes)

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree Regressor": DecisionTreeRegressor(max_depth=8, random_state=42),
        "Random Forest Regressor": RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1),
        "Gradient Boosting Regressor": GradientBoostingRegressor(n_estimators=100, max_depth=5, learning_rate=0.08, random_state=42),
    }

    results = []
    fitted_pipelines = {}

    for name, model in models.items():
        pipe = Pipeline(steps=[("preprocessor", preprocessor), ("regressor", model)])
        pipe.fit(X_train, y_train)

        y_pred = pipe.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)

        results.append({
            "Mode": mode_title,
            "Model": name,
            "MSE": round(mse, 4),
            "RMSE": round(rmse, 4),
            "MAE": round(mae, 4),
            "R2 Score": round(r2, 4),
        })
        fitted_pipelines[name] = pipe

    res_df = pd.DataFrame(results)
    print(res_df.to_string(index=False))
    return res_df, fitted_pipelines


def plot_feature_importance(fitted_pipe, output_path="task1_feature_importance.png"):
    """
    Extracts feature names and relative importances from the fitted pipeline.
    """
    preprocessor = fitted_pipe.named_steps["preprocessor"]
    model = fitted_pipe.named_steps["regressor"]

    cat_encoder = preprocessor.named_transformers_["cat"].named_steps["onehot"]
    cat_feature_names = cat_encoder.get_feature_names_out()
    num_feature_names = preprocessor.transformers_[0][2]
    all_feature_names = list(num_feature_names) + list(cat_feature_names)

    importances = model.feature_importances_
    feat_df = pd.DataFrame({
        "Feature": all_feature_names,
        "Importance": importances
    }).sort_values(by="Importance", ascending=False).reset_index(drop=True)

    top_n = 12
    top_feats = feat_df.head(top_n).copy()

    readable_names = {
        "Log_Votes": "Review Volume (Log Votes)",
        "Longitude": "Longitude (Geographic Location)",
        "Latitude": "Latitude (Geographic Location)",
        "Average Cost for two": "Average Cost for Two",
        "Price range": "Price Range (Tier 1 - 4)",
        "Num_Cuisines": "Number of Cuisines Offered",
        "Country Code": "Country Code",
        "Has Online delivery": "Has Online Delivery",
        "Has Table booking": "Has Table Booking",
        "Is delivering now": "Is Delivering Now",
    }
    top_feats["Readable_Feature"] = top_feats["Feature"].apply(
        lambda f: readable_names.get(f, f.replace("x2_", "Cuisine: ").replace("x0_", "City: ").replace("x3_", "Locality: "))
    )

    plt.figure(figsize=(10, 6))
    palette = sns.color_palette("mako", top_n)
    ax = sns.barplot(
        x="Importance",
        y="Readable_Feature",
        data=top_feats,
        palette=palette,
        hue="Readable_Feature",
        legend=False
    )
    plt.title(f"Top {top_n} Most Influential Features on Restaurant Ratings", fontsize=13, weight="bold")
    plt.xlabel("Feature Importance (Relative Gini / Split Gain)")
    plt.ylabel("Features")

    for i, v in enumerate(top_feats["Importance"]):
        ax.text(v + 0.002, i, f"{v * 100:.1f}%", va="center", fontsize=9, color="black")

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"\nFeature importance visualization saved successfully -> '{output_path}'")
    return top_feats


def main():
    print("=" * 70)
    print("COGNIFYZ MACHINE LEARNING INTERNSHIP - TASK 1: RESTAURANT RATING PREDICTION")
    print("=" * 70)

    df_cleaned, top_cuisines, top_localities = load_and_preprocess_data("Dataset .csv")

    # Filter for rated establishments (Aggregate rating > 0)
    df_rated = df_cleaned[df_cleaned["Aggregate rating"] > 0].copy()
    print(f"\nTotal rated restaurant records for ML modeling: {len(df_rated)} rows.")

    X = df_rated.drop(columns=["Aggregate rating"])
    y = df_rated["Aggregate rating"]

    # Strict 80/20 train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42
    )

    # 1. Evaluate Mode 1 (With Review Volume: Log_Votes)
    res_mode1, pipes_mode1 = train_and_evaluate_models(
        X_train, X_test, y_train, y_test, include_votes=True, mode_title="Mode 1 (With Votes)"
    )

    # 2. Evaluate Mode 2 (Without Review Volume: Inherent characteristics)
    X_train_no_votes = X_train.drop(columns=["Log_Votes"])
    X_test_no_votes = X_test.drop(columns=["Log_Votes"])
    res_mode2, pipes_mode2 = train_and_evaluate_models(
        X_train_no_votes, X_test_no_votes, y_train, y_test, include_votes=False, mode_title="Mode 2 (Pre-Launch)"
    )

    # 3. Overall Comparative Summary
    print("\n" + "=" * 70)
    print("FINAL CONSOLIDATED MODEL PERFORMANCE COMPARISON")
    print("=" * 70)
    final_comparison = pd.concat([res_mode1, res_mode2], ignore_index=True)
    print(final_comparison.to_string(index=False))

    # 4. Generate Feature Importance Plot for Random Forest
    rf_mode1 = pipes_mode1["Random Forest Regressor"]
    top_features = plot_feature_importance(rf_mode1, "task1_feature_importance.png")

    # 5. Display Sample Unseen Test Predictions vs Actual Ratings
    rf_preds = rf_mode1.predict(X_test)
    sample_eval = pd.DataFrame({
        "Actual Rating": y_test.values[:10],
        "Predicted Rating": np.round(rf_preds[:10], 2),
        "Absolute Error": np.round(np.abs(y_test.values[:10] - rf_preds[:10]), 2),
        "Cost For Two": X_test["Average Cost for two"].values[:10],
        "Primary Cuisine": X_test["Primary_Cuisine"].values[:10],
    })
    print("\nSample Test Set Predictions (First 10 Unseen Restaurants):")
    print(sample_eval.to_string(index=False))

    print("\n" + "=" * 70)
    print("TASK 1 COMPLETED SUCCESSFULLY!")
    print("=" * 70)


if __name__ == "__main__":
    main()
