"""
Training & Serialization Script for Two-Mode Restaurant Prediction:
1. Mode 1: Established / Existing Restaurant Model (WITH Log_Votes)
   - Features: Location, Cuisines, Pricing, Services, Log_Votes, Price_Votes_Interaction
   - Target: Test R² ≈ 0.6654, MAE ≈ 0.2398
   - Saved as: 'restaurant_model_with_votes.pkl'

2. Mode 2: Pre-Launch / New Restaurant Model (WITHOUT Log_Votes)
   - Features: Location, Cuisines, Pricing, Services (Zero hypothetical vote assumption)
   - Target: Test R² ≈ 0.5587, MAE ≈ 0.2890
   - Saved as: 'restaurant_model_without_votes.pkl'

3. Metadata & Lookup Bundle:
   - Saved as: 'restaurant_data.pkl'
"""

import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
from sklearn.ensemble import GradientBoostingRegressor, VotingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def train_and_save_dual_models():
    print("=" * 70)
    print("STEP 1: INGESTION & DATASET PREPARATION")
    print("=" * 70)
    df_raw = pd.read_csv("Dataset .csv", encoding="utf-8", encoding_errors="replace")
    df_raw.columns = [c.strip().replace("\ufeff", "") for c in df_raw.columns]
    
    # Train strictly on rated restaurants
    rated = df_raw[df_raw["Aggregate rating"] > 0].copy()

    rated["Cuisines"] = rated["Cuisines"].fillna("Unknown")
    rated["Num_Cuisines"] = rated["Cuisines"].apply(lambda x: len(str(x).split(",")))
    rated["Primary_Cuisine"] = rated["Cuisines"].apply(lambda x: str(x).split(",")[0].strip())
    top_cuisines = list(rated["Primary_Cuisine"].value_counts().nlargest(40).index)
    rated["Primary_Cuisine"] = rated["Primary_Cuisine"].apply(lambda x: x if x in top_cuisines else "Other")

    top_localities = list(rated["Locality"].value_counts().nlargest(60).index)
    rated["Locality_Cleaned"] = rated["Locality"].apply(lambda x: x if x in top_localities else "Other")

    for col in ["Has Table booking", "Has Online delivery", "Is delivering now"]:
        rated[col] = rated[col].astype(str).str.strip().str.capitalize().map({"Yes": 1, "No": 0}).fillna(0).astype(int)

    rated["Log_Votes"] = np.log1p(rated["Votes"].clip(lower=0))
    rated["Log_Cost"] = np.log1p(rated["Average Cost for two"].clip(lower=0))
    rated["Price_Votes_Interaction"] = rated["Price range"] * rated["Log_Votes"]

    cols_to_drop = [
        "Restaurant ID", "Restaurant Name", "Address", "Locality", "Locality Verbose", 
        "Rating color", "Rating text", "Switch to order menu", "Cuisines", "Votes", "Average Cost for two"
    ]
    df_clean = rated.drop(columns=[c for c in cols_to_drop if c in rated.columns])

    # Target
    y = df_clean["Aggregate rating"]

    # Feature sets
    X_with_votes = df_clean.drop(columns=["Aggregate rating"])
    X_without_votes = X_with_votes.drop(columns=["Log_Votes", "Price_Votes_Interaction"])

    # Synchronized 80/20 train/test split
    X_train_w, X_test_w, y_train, y_test = train_test_split(X_with_votes, y, test_size=0.20, random_state=42)
    X_train_wo, X_test_wo, _, _ = train_test_split(X_without_votes, y, test_size=0.20, random_state=42)

    cat_cols = ["City", "Currency", "Primary_Cuisine", "Locality_Cleaned"]

    # --- PIPELINE BUILDER ---
    def build_ensemble_pipeline(num_features):
        prep = ColumnTransformer([
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num_features),
            ("cat", Pipeline([("imp", SimpleImputer(strategy="constant", fill_value="Other")), ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False))]), cat_cols)
        ])
        
        xgb = XGBRegressor(n_estimators=250, max_depth=5, learning_rate=0.06, subsample=0.85, colsample_bytree=0.8, random_state=42)
        lgb = LGBMRegressor(n_estimators=250, max_depth=6, learning_rate=0.06, num_leaves=28, subsample=0.85, random_state=42, verbose=-1)
        gb = GradientBoostingRegressor(n_estimators=250, max_depth=5, learning_rate=0.06, subsample=0.85, random_state=42)
        ensemble = VotingRegressor([("xgb", xgb), ("lgb", lgb), ("gb", gb)], weights=[0.4, 0.4, 0.2])

        return Pipeline([("prep", prep), ("reg", ensemble)])

    # 1. Train Mode 1: With Votes
    print("\n" + "=" * 70)
    print("STEP 2: TRAINING MODE 1 (ESTABLISHED RESTAURANT - WITH VOTES)")
    print("=" * 70)
    num_cols_w = [
        "Country Code", "Longitude", "Latitude", "Price range", "Num_Cuisines", 
        "Log_Votes", "Log_Cost", "Has Table booking", "Has Online delivery", "Is delivering now", "Price_Votes_Interaction"
    ]
    pipe_w = build_ensemble_pipeline(num_cols_w)
    pipe_w.fit(X_train_w, y_train)
    preds_w = pipe_w.predict(X_test_w)
    
    r2_w = float(r2_score(y_test, preds_w))
    mae_w = float(mean_absolute_error(y_test, preds_w))
    rmse_w = float(np.sqrt(mean_squared_error(y_test, preds_w)))
    cv_w = float(cross_val_score(pipe_w, X_train_w, y_train, cv=5, scoring="r2", n_jobs=-1).mean())
    print(f"Mode 1 Metrics -> Test R²: {r2_w:.4f} | Test MAE: {mae_w:.4f} | Test RMSE: {rmse_w:.4f} | 5-Fold CV: {cv_w:.4f}")

    # 2. Train Mode 2: Without Votes
    print("\n" + "=" * 70)
    print("STEP 3: TRAINING MODE 2 (NEW RESTAURANT - WITHOUT VOTES)")
    print("=" * 70)
    num_cols_wo = [
        "Country Code", "Longitude", "Latitude", "Price range", "Num_Cuisines", 
        "Log_Cost", "Has Table booking", "Has Online delivery", "Is delivering now"
    ]
    pipe_wo = build_ensemble_pipeline(num_cols_wo)
    pipe_wo.fit(X_train_wo, y_train)
    preds_wo = pipe_wo.predict(X_test_wo)

    r2_wo = float(r2_score(y_test, preds_wo))
    mae_wo = float(mean_absolute_error(y_test, preds_wo))
    rmse_wo = float(np.sqrt(mean_squared_error(y_test, preds_wo)))
    cv_wo = float(cross_val_score(pipe_wo, X_train_wo, y_train, cv=5, scoring="r2", n_jobs=-1).mean())
    print(f"Mode 2 Metrics -> Test R²: {r2_wo:.4f} | Test MAE: {mae_wo:.4f} | Test RMSE: {rmse_wo:.4f} | 5-Fold CV: {cv_wo:.4f}")

    # 3. Save Artifacts
    print("\n" + "=" * 70)
    print("STEP 4: SERIALIZING DUAL MODEL ARTIFACTS")
    print("=" * 70)
    joblib.dump(pipe_w, "restaurant_model_with_votes.pkl")
    joblib.dump(pipe_wo, "restaurant_model_without_votes.pkl")
    # Maintain backwards compatibility
    joblib.dump(pipe_w, "restaurant_model.pkl")

    # Prepare lookup bundle
    lookup_df = df_raw.copy()
    lookup_df["Cuisines"] = lookup_df["Cuisines"].fillna("Unknown")
    for col in ["Has Table booking", "Has Online delivery", "Is delivering now"]:
        lookup_df[f"{col}_num"] = lookup_df[col].astype(str).str.strip().str.capitalize().map({"Yes": 1, "No": 0}).fillna(0).astype(int)

    lookup_df["Num_Cuisines"] = lookup_df["Cuisines"].apply(lambda x: len(str(x).split(",")))
    lookup_df["Primary_Cuisine_Raw"] = lookup_df["Cuisines"].apply(lambda x: str(x).split(",")[0].strip())
    lookup_df["Primary_Cuisine"] = lookup_df["Primary_Cuisine_Raw"].apply(lambda x: x if x in top_cuisines else "Other")
    lookup_df["Locality_Cleaned"] = lookup_df["Locality"].apply(lambda x: x if x in top_localities else "Other")
    lookup_df["Display_Label"] = lookup_df["Restaurant Name"] + " (" + lookup_df["Locality"] + ", " + lookup_df["City"] + ")"

    bundle = {
        "lookup_df": lookup_df,
        "top_cuisines": top_cuisines,
        "top_localities": top_localities,
        "cities": sorted(df_raw["City"].dropna().unique().tolist()),
        "currencies": sorted(df_raw["Currency"].dropna().unique().tolist()),
        "dataset_stats": {
            "total_restaurants": len(df_raw),
            "rated_restaurants": len(rated),
            "unrated_restaurants": len(df_raw) - len(rated),
            "average_rating": float(rated["Aggregate rating"].mean()),
        },
        "mode_1_metrics": {
            "model_name": "Ensemble (XGB+LGB+GB) with Log_Votes",
            "r2_score": r2_w,
            "mae": mae_w,
            "rmse": rmse_w,
            "cv_r2": cv_w,
        },
        "mode_2_metrics": {
            "model_name": "Ensemble (XGB+LGB+GB) without Votes",
            "r2_score": r2_wo,
            "mae": mae_wo,
            "rmse": rmse_wo,
            "cv_r2": cv_wo,
        },
        # Compatibility key
        "evaluation_metrics": {
            "model_name": "Two-Mode Voting Ensemble",
            "r2_score": r2_w,
            "mae": mae_w,
            "rmse": rmse_w,
        }
    }
    joblib.dump(bundle, "restaurant_data.pkl")
    print("Dual models and lookup bundle successfully saved!")


if __name__ == "__main__":
    train_and_save_dual_models()
