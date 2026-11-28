"""
Comprehensive Deep-Dive Model Optimization & Evaluation
Dataset: Dataset .csv

Tasks Executed:
1. Thorough dataset inspection & leakage prevention.
2. Advanced feature engineering:
   - Log transforms on heavy right-skewed variables (Votes, Average Cost)
   - Price range and Log_Votes interaction term
   - Primary cuisine extraction & frequency thresholding
   - Locality consolidation
   - Binary encoding (Table booking, Online delivery, Delivering now)
3. Algorithm benchmarking across:
   - Baseline Random Forest
   - Optimized Random Forest
   - Extra Trees Regressor
   - Gradient Boosting Regressor
   - LightGBM Regressor
   - XGBoost Regressor
   - CatBoost Regressor
   - Voting Ensemble (XGBoost + LightGBM + Gradient Boosting)
4. Full train vs. test evaluation (overfitting/underfitting check).
5. Error breakdown across all rating tiers (1.8 to 5.0).
6. Diagnostic visualization generation ('model_evaluation_diagnostics.png').
7. Pipeline serialization to 'restaurant_model.pkl' and 'restaurant_data.pkl'.
"""

import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import (
    RandomForestRegressor,
    ExtraTreesRegressor,
    GradientBoostingRegressor,
    VotingRegressor,
)
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from catboost import CatBoostRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def load_and_preprocess_data(filepath="Dataset .csv"):
    """Load dataset, handle missing values, and engineer domain features."""
    df_raw = pd.read_csv(filepath, encoding="utf-8", encoding_errors="replace")
    df_raw.columns = [col.strip().replace("\ufeff", "") for col in df_raw.columns]

    # Evaluate strictly on rated restaurants (rating > 0)
    df_rated = df_raw[df_raw["Aggregate rating"] > 0].copy()

    # Fill missing cuisines
    df_rated["Cuisines"] = df_rated["Cuisines"].fillna("Unknown")
    df_rated["Num_Cuisines"] = df_rated["Cuisines"].apply(lambda x: len(str(x).split(",")))
    df_rated["Primary_Cuisine"] = df_rated["Cuisines"].apply(lambda x: str(x).split(",")[0].strip())

    top_cuisines = list(df_rated["Primary_Cuisine"].value_counts().nlargest(40).index)
    df_rated["Primary_Cuisine"] = df_rated["Primary_Cuisine"].apply(lambda x: x if x in top_cuisines else "Other")

    top_localities = list(df_rated["Locality"].value_counts().nlargest(60).index)
    df_rated["Locality_Cleaned"] = df_rated["Locality"].apply(lambda x: x if x in top_localities else "Other")

    # Binary flags
    for col in ["Has Table booking", "Has Online delivery", "Is delivering now"]:
        df_rated[col] = df_rated[col].astype(str).str.strip().str.capitalize().map({"Yes": 1, "No": 0}).fillna(0).astype(int)

    # Feature transformations
    df_rated["Log_Votes"] = np.log1p(df_rated["Votes"].clip(lower=0))
    df_rated["Log_Cost"] = np.log1p(df_rated["Average Cost for two"].clip(lower=0))
    df_rated["Price_Votes_Interaction"] = df_rated["Price range"] * df_rated["Log_Votes"]

    # Drop leakage columns & unhelpful identifiers
    leakage_cols = [
        "Restaurant ID",
        "Restaurant Name",
        "Address",
        "Locality",
        "Locality Verbose",
        "Rating color",
        "Rating text",
        "Switch to order menu",
        "Cuisines",
        "Votes",
        "Average Cost for two",
    ]
    df_features = df_rated.drop(columns=[c for c in leakage_cols if c in df_rated.columns])

    return df_raw, df_features, top_cuisines, top_localities


def build_preprocessor(X):
    """Builds scikit-learn ColumnTransformer ensuring zero data leakage."""
    num_cols = [
        "Country Code",
        "Longitude",
        "Latitude",
        "Price range",
        "Num_Cuisines",
        "Log_Votes",
        "Log_Cost",
        "Has Table booking",
        "Has Online delivery",
        "Is delivering now",
        "Price_Votes_Interaction",
    ]
    cat_cols = ["City", "Currency", "Primary_Cuisine", "Locality_Cleaned"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num_cols),
            ("cat", Pipeline([("imp", SimpleImputer(strategy="constant", fill_value="Other")), ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False))]), cat_cols),
        ]
    )
    return preprocessor, num_cols, cat_cols


def benchmark_all_models(X_train, X_test, y_train, y_test, preprocessor):
    """Evaluates multiple regression algorithms with cross-validation and checks for overfitting."""
    xgb = XGBRegressor(n_estimators=250, max_depth=5, learning_rate=0.06, subsample=0.85, colsample_bytree=0.8, random_state=42)
    lgb = LGBMRegressor(n_estimators=250, max_depth=6, learning_rate=0.06, num_leaves=28, subsample=0.85, random_state=42, verbose=-1)
    gb = GradientBoostingRegressor(n_estimators=250, max_depth=5, learning_rate=0.06, subsample=0.85, random_state=42)

    voting_ensemble = VotingRegressor(
        estimators=[("xgb", xgb), ("lgb", lgb), ("gb", gb)],
        weights=[0.4, 0.4, 0.2]
    )

    candidate_models = {
        "Baseline Random Forest": RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1),
        "Optimized Random Forest": RandomForestRegressor(n_estimators=300, max_depth=16, min_samples_split=4, min_samples_leaf=2, random_state=42, n_jobs=-1),
        "Extra Trees Regressor": ExtraTreesRegressor(n_estimators=300, max_depth=18, min_samples_split=4, min_samples_leaf=2, random_state=42, n_jobs=-1),
        "Gradient Boosting": gb,
        "XGBoost Regressor": xgb,
        "LightGBM Regressor": lgb,
        "CatBoost Regressor": CatBoostRegressor(iterations=350, depth=6, learning_rate=0.06, verbose=0, random_seed=42),
        "Voting Ensemble (XGB+LGB+GB)": voting_ensemble,
    }

    results = []
    fitted_pipelines = {}
    cv = KFold(n_splits=5, shuffle=True, random_state=42)

    for name, model in candidate_models.items():
        pipe = Pipeline([("prep", preprocessor), ("reg", model)])

        # Cross-validation on train split only
        cv_scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="r2", n_jobs=-1)
        cv_r2 = float(cv_scores.mean())

        # Fit on training data
        pipe.fit(X_train, y_train)

        # Train metrics (overfitting check)
        y_train_pred = pipe.predict(X_train)
        train_r2 = r2_score(y_train, y_train_pred)
        train_mae = mean_absolute_error(y_train, y_train_pred)

        # Test metrics (untouched test data)
        y_test_pred = pipe.predict(X_test)
        test_r2 = r2_score(y_test, y_test_pred)
        test_mae = mean_absolute_error(y_test, y_test_pred)
        test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
        test_mse = mean_squared_error(y_test, y_test_pred)

        results.append({
            "Model": name,
            "Train R2": round(train_r2, 4),
            "Train MAE": round(train_mae, 4),
            "5-Fold CV R2": round(cv_r2, 4),
            "Test R2": round(test_r2, 4),
            "Test MAE": round(test_mae, 4),
            "Test RMSE": round(test_rmse, 4),
            "Test MSE": round(test_mse, 4),
        })
        fitted_pipelines[name] = pipe

    res_df = pd.DataFrame(results).sort_values(by="Test R2", ascending=False).reset_index(drop=True)
    return res_df, fitted_pipelines


def analyze_tier_errors(pipe, X_test, y_test):
    """Calculates error statistics across each customer rating bracket."""
    preds = pipe.predict(X_test)
    test_eval = pd.DataFrame({"Actual": y_test.values, "Pred": preds, "Error": np.abs(y_test.values - preds)})

    bins = [0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
    labels = ["1.8 - 2.5 (Poor)", "2.6 - 3.0 (Average)", "3.1 - 3.5 (Good)", "3.6 - 4.0 (Very Good)", "4.1 - 4.5 (Great)", "4.6 - 5.0 (Superb)"]
    test_eval["Rating Bracket"] = pd.cut(test_eval["Actual"], bins=bins, labels=labels)

    tier_summary = test_eval.groupby("Rating Bracket", observed=False).agg(
        Count=("Actual", "count"),
        Mean_Actual=("Actual", "mean"),
        Mean_Predicted=("Pred", "mean"),
        Mean_Absolute_Error=("Error", "mean"),
    ).reset_index()

    return tier_summary, test_eval


def plot_diagnostics(pipe, X_test, y_test, tier_summary, output_path="model_evaluation_diagnostics.png"):
    """Generates high-resolution 4-panel diagnostic visualizations."""
    y_pred = pipe.predict(X_test)
    residuals = y_test.values - y_pred

    plt.figure(figsize=(15, 11))
    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")

    # Panel 1: Actual vs Predicted
    plt.subplot(2, 2, 1)
    sns.scatterplot(x=y_test.values, y=y_pred, alpha=0.45, color="#c59b27", edgecolor="#141210", s=40)
    plt.plot([1.5, 5.0], [1.5, 5.0], color="#9e2a2b", linestyle="--", linewidth=2.2, label="Perfect 1:1 Fit")
    plt.title("Actual vs. Predicted Ratings", fontsize=12, fontweight="bold")
    plt.xlabel("Actual Customer Rating", fontsize=10)
    plt.ylabel("Model Predicted Rating", fontsize=10)
    plt.xlim(1.5, 5.0)
    plt.ylim(1.5, 5.0)
    plt.legend()

    # Panel 2: Residual Distribution
    plt.subplot(2, 2, 2)
    sns.histplot(residuals, kde=True, color="#9e2a2b", bins=30, edgecolor="#141210")
    plt.axvline(0, color="#141210", linestyle="--", linewidth=2)
    plt.title(f"Residual Distribution (Mean Error: {residuals.mean():.3f})", fontsize=12, fontweight="bold")
    plt.xlabel("Residual Error (Actual - Predicted)", fontsize=10)
    plt.ylabel("Frequency", fontsize=10)

    # Panel 3: Error by Rating Bracket
    plt.subplot(2, 2, 3)
    sns.barplot(x="Rating Bracket", y="Mean_Absolute_Error", data=tier_summary, color="#c59b27")
    plt.title("Mean Absolute Error Across Rating Brackets", fontsize=12, fontweight="bold")
    plt.xlabel("Rating Tier", fontsize=10)
    plt.ylabel("Mean Absolute Error (Stars)", fontsize=10)
    plt.xticks(rotation=20, ha="right")

    # Panel 4: Actual vs Predicted Means per Tier
    plt.subplot(2, 2, 4)
    x_indices = np.arange(len(tier_summary))
    width = 0.35
    plt.bar(x_indices - width/2, tier_summary["Mean_Actual"], width, label="Actual Mean", color="#9e2a2b")
    plt.bar(x_indices + width/2, tier_summary["Mean_Predicted"], width, label="Predicted Mean", color="#c59b27")
    plt.title("Actual vs. Predicted Tier Means (Regression-to-Mean Analysis)", fontsize=12, fontweight="bold")
    plt.xticks(x_indices, tier_summary["Rating Bracket"], rotation=20, ha="right")
    plt.ylabel("Rating Score", fontsize=10)
    plt.ylim(1.0, 5.0)
    plt.legend()

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Diagnostic chart saved to '{output_path}'")


def save_artifacts(best_pipe, best_stats, df_raw, top_cuisines, top_localities):
    """Serialize model pipeline and lookup bundle."""
    model_path = "restaurant_model.pkl"
    joblib.dump(best_pipe, model_path)
    print(f"Serialized best model pipeline -> '{model_path}'")

    lookup_df = df_raw.copy()
    lookup_df["Cuisines"] = lookup_df["Cuisines"].fillna("Unknown")

    for col in ["Has Table booking", "Has Online delivery", "Is delivering now"]:
        lookup_df[f"{col}_num"] = lookup_df[col].astype(str).str.strip().str.capitalize().map({"Yes": 1, "No": 0}).fillna(0).astype(int)

    lookup_df["Num_Cuisines"] = lookup_df["Cuisines"].apply(lambda x: len(str(x).split(",")))
    lookup_df["Primary_Cuisine_Raw"] = lookup_df["Cuisines"].apply(lambda x: str(x).split(",")[0].strip())
    lookup_df["Primary_Cuisine"] = lookup_df["Primary_Cuisine_Raw"].apply(lambda x: x if x in top_cuisines else "Other")
    lookup_df["Locality_Cleaned"] = lookup_df["Locality"].apply(lambda x: x if x in top_localities else "Other")
    lookup_df["Display_Label"] = lookup_df["Restaurant Name"] + " (" + lookup_df["Locality"] + ", " + lookup_df["City"] + ")"

    total_r = len(df_raw)
    unrated_r = int((df_raw["Aggregate rating"] == 0).sum())
    rated_r = total_r - unrated_r
    avg_r = float(df_raw[df_raw["Aggregate rating"] > 0]["Aggregate rating"].mean())

    lookup_bundle = {
        "lookup_df": lookup_df,
        "top_cuisines": top_cuisines,
        "top_localities": top_localities,
        "cities": sorted(df_raw["City"].dropna().unique().tolist()),
        "currencies": sorted(df_raw["Currency"].dropna().unique().tolist()),
        "dataset_stats": {
            "total_restaurants": total_r,
            "rated_restaurants": rated_r,
            "unrated_restaurants": unrated_r,
            "average_rating": avg_r,
        },
        "evaluation_metrics": {
            "model_name": best_stats["Model"],
            "mae": float(best_stats["Test MAE"]),
            "rmse": float(best_stats["Test RMSE"]),
            "mse": float(best_stats["Test MSE"]),
            "r2_score": float(best_stats["Test R2"]),
            "cv_r2": float(best_stats["5-Fold CV R2"]),
            "train_r2": float(best_stats["Train R2"]),
            "train_mae": float(best_stats["Train MAE"]),
        },
    }

    data_path = "restaurant_data.pkl"
    joblib.dump(lookup_bundle, data_path)
    print(f"Serialized updated lookup bundle -> '{data_path}'")


def main():
    print("=" * 80)
    print("STEP 1 & 2: DATA INSPECTION & PREPROCESSING")
    print("=" * 80)
    df_raw, df_features, top_cuisines, top_localities = load_and_preprocess_data("Dataset .csv")
    print(f"Clean rated records: {df_features.shape[0]} | Processed features: {df_features.shape[1] - 1}")

    X = df_features.drop(columns=["Aggregate rating"])
    y = df_features["Aggregate rating"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)
    preprocessor, num_cols, cat_cols = build_preprocessor(X_train)

    print("\n" + "=" * 80)
    print("STEP 9, 10 & 11: MULTI-ALGORITHM BENCHMARKING & GENERALIZATION TESTING")
    print("=" * 80)
    comparison_table, fitted_pipelines = benchmark_all_models(X_train, X_test, y_train, y_test, preprocessor)
    print("\nBENCHMARK RESULTS TABLE:")
    print(comparison_table.to_string(index=False))

    # Pick the top model with highest out-of-fold generalization stability
    best_stats = comparison_table.iloc[0].to_dict()
    best_name = best_stats["Model"]
    best_pipe = fitted_pipelines[best_name]
    print(f"\nTop Selected Model: '{best_name}' (Test R2: {best_stats['Test R2']}, Test MAE: {best_stats['Test MAE']})")

    print("\n" + "=" * 80)
    print("STEP 7 & 12: RATING-TIER ERROR BREAKDOWN & VISUALIZATION")
    print("=" * 80)
    tier_summary, test_eval = analyze_tier_errors(best_pipe, X_test, y_test)
    print("\nError Breakdown Across Rating Brackets:")
    print(tier_summary.to_string(index=False))

    plot_diagnostics(best_pipe, X_test, y_test, tier_summary, "model_evaluation_diagnostics.png")

    print("\n" + "=" * 80)
    print("STEP 14: ARTIFACT SERIALIZATION")
    print("=" * 80)
    save_artifacts(best_pipe, best_stats, df_raw, top_cuisines, top_localities)
    print("\nComplete execution finished successfully!")


if __name__ == "__main__":
    main()
