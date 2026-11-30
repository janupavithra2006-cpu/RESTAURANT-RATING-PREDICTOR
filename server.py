import os
import joblib
import numpy as np
import pandas as pd
import shap
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- LOAD DUAL MODEL PIPELINES & LOOKUP DATA ---
PATH_MODEL_WITH_VOTES = "restaurant_model_with_votes.pkl"
PATH_MODEL_WITHOUT_VOTES = "restaurant_model_without_votes.pkl"
DATA_PATH = "restaurant_data.pkl"

if not os.path.exists(PATH_MODEL_WITH_VOTES) or not os.path.exists(PATH_MODEL_WITHOUT_VOTES) or not os.path.exists(DATA_PATH):
    raise FileNotFoundError("Dual model artifacts missing. Run 'python train_dual_modes.py' first.")

model_mode1 = joblib.load(PATH_MODEL_WITH_VOTES)       # Mode 1: With Log_Votes
model_mode2 = joblib.load(PATH_MODEL_WITHOUT_VOTES)    # Mode 2: Without Votes
bundle = joblib.load(DATA_PATH)

lookup_df = bundle["lookup_df"]
top_cuisines = bundle["top_cuisines"]
top_localities = bundle["top_localities"]
cities = bundle["cities"]
currencies = bundle["currencies"]
stats = bundle.get("dataset_stats", {})
default_mode1 = {"r2_score": 0.6654, "mae": 0.2398, "rmse": 0.3217}
default_mode2 = {"r2_score": 0.5587, "mae": 0.2890, "rmse": 0.3694}
mode1_stats = bundle.get("mode_1_metrics", bundle.get("evaluation_metrics", default_mode1))
mode2_stats = bundle.get("mode_2_metrics", default_mode2)
train_restaurant_ids = bundle.get("train_restaurant_ids", set())
test_restaurant_ids = bundle.get("test_restaurant_ids", set())

# --- GLOBAL HIERARCHY: COUNTRIES -> CITIES -> LOCALITIES ---
from world_catalog import WORLD_COUNTRIES_DATA

country_catalog = {}
# 1. Initialize with comprehensive global countries and cities
for c_name, c_info in sorted(WORLD_COUNTRIES_DATA.items()):
    country_catalog[c_name] = {
        "code": c_info["code"],
        "currency": c_info.get("currency", "Dollar($)"),
        "cities": c_info.get("cities", {}),
    }

# 2. Enrich with exact locality distributions from the original Dataset .csv
try:
    COUNTRY_CODE_MAP = {
        1: "India", 14: "Australia", 30: "Brazil", 37: "Canada",
        94: "Indonesia", 148: "New Zealand", 162: "Philippines",
        166: "Qatar", 184: "Singapore", 189: "South Africa",
        191: "Sri Lanka", 208: "Turkey", 214: "UAE",
        215: "United Kingdom", 216: "United States"
    }
    _raw_df = pd.read_csv("Dataset .csv", encoding_errors="replace")
    _raw_df.columns = [c.strip().replace("\ufeff", "") for c in _raw_df.columns]
    _raw_df["Country"] = _raw_df["Country Code"].map(COUNTRY_CODE_MAP)

    for c_name, c_group in _raw_df.dropna(subset=["Country"]).groupby("Country"):
        if c_name not in country_catalog:
            country_catalog[c_name] = {
                "code": int(c_group["Country Code"].iloc[0]),
                "currency": str(c_group["Currency"].mode().iloc[0]),
                "cities": {}
            }
        c_dict = country_catalog[c_name]["cities"]
        for ct_name, ct_group in c_group.groupby("City"):
            ct_locs = sorted([str(l) for l in ct_group["Locality"].dropna().unique().tolist() if str(l).strip()])
            lat = round(float(ct_group["Latitude"].median()), 4)
            lon = round(float(ct_group["Longitude"].median()), 4)
            ct_curr = str(ct_group["Currency"].mode().iloc[0])
            if ct_name not in c_dict:
                c_dict[ct_name] = {
                    "lat": lat,
                    "lon": lon,
                    "currency": ct_curr,
                    "localities": ct_locs
                }
            else:
                # Merge existing and dataset localities without duplicates
                combined = list(dict.fromkeys(c_dict[ct_name].get("localities", []) + ct_locs))
                c_dict[ct_name]["localities"] = combined
except Exception as e:
    print("Notice: Error during Dataset .csv catalog enrichment:", e)

# Initialize TreeExplainers for SHAP feature attribution
prep1 = model_mode1.named_steps["prep"]
reg1 = model_mode1.named_steps["reg"]
explainer_xgb1 = shap.TreeExplainer(reg1.estimators_[0])
explainer_lgb1 = shap.TreeExplainer(reg1.estimators_[1])
explainer_gb1 = shap.TreeExplainer(reg1.estimators_[2])

prep2 = model_mode2.named_steps["prep"]
reg2 = model_mode2.named_steps["reg"]
explainer_xgb2 = shap.TreeExplainer(reg2.estimators_[0])
explainer_lgb2 = shap.TreeExplainer(reg2.estimators_[1])
explainer_gb2 = shap.TreeExplainer(reg2.estimators_[2])


def compute_shap_factors(prep, explainers, df_in, mode_type="mode1", raw_inputs=None):
    """
    Computes genuine SHAP feature contributions for a specific prediction,
    grouping one-hot/scaled columns into high-level intuitive factors.
    """
    try:
        X_trans = prep.transform(df_in)
        s_xgb = explainers[0].shap_values(X_trans)[0]
        s_lgb = explainers[1].shap_values(X_trans)[0]
        s_gb = explainers[2].shap_values(X_trans)[0]
        s_ens = 0.4 * s_xgb + 0.4 * s_lgb + 0.2 * s_gb

        num_cols = prep.transformers_[0][2]
        cat_encoder = prep.named_transformers_["cat"].named_steps["ohe"]
        cat_cols = cat_encoder.get_feature_names_out(prep.transformers_[1][2])
        all_feature_names = list(num_cols) + list(cat_cols)

        raw = raw_inputs or {}
        feat_impacts = {}
        detail_dict = {
            "Review Engagement Volume": f"{int(raw.get('Votes', 0)):,} votes" if mode_type == "mode1" else "N/A",
            "Dining Affordability Tier": f"Tier {raw.get('Price range', 2)}/4",
            "Average Cost for Two": f"{raw.get('Currency', 'Rs.')} {float(raw.get('Average Cost for two', 0)):,.0f}",
            "Table Booking Availability": "Available" if raw.get("Has Table booking", 0) else "Not Available",
            "Online Delivery Service": "Available" if raw.get("Has Online delivery", 0) else "Not Available",
            "Cuisine Specialty": str(raw.get("Primary_Cuisine", "Standard")),
            "Geographical Dining Hub": f"{raw.get('Locality', 'Locality')}, {raw.get('City', 'City')}",
        }

        for name, val in zip(all_feature_names, s_ens):
            if "Votes" in name:
                key = "Review Engagement Volume"
            elif "Cost" in name:
                key = "Average Cost for Two"
            elif "Price range" in name:
                key = "Dining Affordability Tier"
            elif "Table booking" in name:
                key = "Table Booking Availability"
            elif "Online delivery" in name or "delivering" in name:
                key = "Online Delivery Service"
            elif "Primary_Cuisine" in name or "Num_Cuisines" in name:
                key = "Cuisine Specialty"
            elif "City" in name or "Locality" in name or "Latitude" in name or "Longitude" in name:
                key = "Geographical Dining Hub"
            else:
                key = "Regional Market Context"
            feat_impacts[key] = feat_impacts.get(key, 0.0) + val

        # Filter out negligible factors and take top 3
        sorted_factors = sorted(feat_impacts.items(), key=lambda x: abs(x[1]), reverse=True)
        top_factors = []
        for factor_name, impact in sorted_factors[:3]:
            impact_float = float(impact)
            sign = "+" if impact_float >= 0 else "-"
            top_factors.append({
                "factor": factor_name,
                "sign": sign,
                "impact": round(impact_float, 3),
                "detail": detail_dict.get(factor_name, ""),
                "description": f"{sign} {factor_name} ({detail_dict.get(factor_name, '')}) — impact: {impact_float:+.2f} stars"
            })
        return top_factors
    except Exception as e:
        return [{"factor": "Model Explanation Unavailable", "sign": "", "impact": 0, "detail": str(e), "description": "SHAP attribution unavailable for this instance."}]


def _to_int_flag(val):
    if isinstance(val, (int, float)):
        return 1 if val > 0 else 0
    if isinstance(val, bool):
        return 1 if val else 0
    s = str(val).strip().lower()
    return 1 if s in ("1", "yes", "true", "t") else 0


def prepare_mode1_input(raw_inputs):
    loc = raw_inputs.get("Locality", "Other")
    cleaned_locality = loc if loc in top_localities else "Other"
    prim_cuis = raw_inputs.get("Primary_Cuisine", "Other")
    cleaned_primary = prim_cuis if prim_cuis in top_cuisines else "Other"

    votes_val = max(0.0, float(raw_inputs.get("Votes", 50)))
    cost_val = max(0.0, float(raw_inputs.get("Average Cost for two", 500)))
    price_range_val = int(raw_inputs.get("Price range", 2))
    log_votes = float(np.log1p(votes_val))

    data = {
        "Country Code": [int(raw_inputs.get("Country Code", 1))],
        "Longitude": [float(raw_inputs.get("Longitude", 77.2195))],
        "Latitude": [float(raw_inputs.get("Latitude", 28.6328))],
        "Price range": [price_range_val],
        "Num_Cuisines": [int(raw_inputs.get("Num_Cuisines", 1))],
        "Log_Votes": [log_votes],
        "Log_Cost": [float(np.log1p(cost_val))],
        "Has Table booking": [_to_int_flag(raw_inputs.get("Has Table booking", 0))],
        "Has Online delivery": [_to_int_flag(raw_inputs.get("Has Online delivery", 0))],
        "Is delivering now": [_to_int_flag(raw_inputs.get("Is delivering now", 0))],
        "Price_Votes_Interaction": [float(price_range_val * log_votes)],
        "City": [str(raw_inputs.get("City", "New Delhi"))],
        "Currency": [str(raw_inputs.get("Currency", "Indian Rupees(Rs.)"))],
        "Primary_Cuisine": [cleaned_primary],
        "Locality_Cleaned": [cleaned_locality],
    }
    return pd.DataFrame(data)


def prepare_mode2_input(raw_inputs):
    loc = raw_inputs.get("Locality", "Other")
    cleaned_locality = loc if loc in top_localities else "Other"
    prim_cuis = raw_inputs.get("Primary_Cuisine", "Other")
    cleaned_primary = prim_cuis if prim_cuis in top_cuisines else "Other"

    cost_val = max(0.0, float(raw_inputs.get("Average Cost for two", 500)))
    price_range_val = int(raw_inputs.get("Price range", 2))

    data = {
        "Country Code": [int(raw_inputs.get("Country Code", 1))],
        "Longitude": [float(raw_inputs.get("Longitude", 77.2195))],
        "Latitude": [float(raw_inputs.get("Latitude", 28.6328))],
        "Price range": [price_range_val],
        "Num_Cuisines": [int(raw_inputs.get("Num_Cuisines", 1))],
        "Log_Cost": [float(np.log1p(cost_val))],
        "Has Table booking": [_to_int_flag(raw_inputs.get("Has Table booking", 0))],
        "Has Online delivery": [_to_int_flag(raw_inputs.get("Has Online delivery", 0))],
        "Is delivering now": [_to_int_flag(raw_inputs.get("Is delivering now", 0))],
        "City": [str(raw_inputs.get("City", "New Delhi"))],
        "Currency": [str(raw_inputs.get("Currency", "Indian Rupees(Rs.)"))],
        "Primary_Cuisine": [cleaned_primary],
        "Locality_Cleaned": [cleaned_locality],
    }
    return pd.DataFrame(data)


@app.route("/")
def index():
    sample_restaurants = lookup_df[["Display_Label", "Restaurant Name", "City"]].head(250).to_dict(orient="records")
    return render_template(
        "index.html",
        stats=stats,
        mode1_stats=mode1_stats,
        mode2_stats=mode2_stats,
        eval_metrics=mode1_stats,
        sample_restaurants=sample_restaurants,
        country_catalog=country_catalog,
        cities=cities,
        currencies=currencies,
        top_cuisines=[c for c in top_cuisines if c != "Other"] + ["Other"],
        top_localities=[l for l in top_localities if l != "Other"] + ["Other"],
    )


@app.route("/api/country_catalog")
def get_country_catalog():
    return jsonify(country_catalog)


@app.route("/api/search_restaurants")
def search_restaurants():
    query = request.args.get("q", "").strip()
    if not query:
        matches = lookup_df[["Display_Label", "Restaurant Name", "City", "Locality"]].head(30)
    else:
        matches = lookup_df[
            lookup_df["Restaurant Name"].str.contains(query, case=False, na=False)
            | lookup_df["City"].str.contains(query, case=False, na=False)
        ][["Display_Label", "Restaurant Name", "City", "Locality"]].head(30)

    results = matches.to_dict(orient="records")
    return jsonify({"results": results})


@app.route("/api/existing_restaurant", methods=["POST"])
def existing_restaurant():
    data = request.json or {}
    display_label = data.get("display_label", "").strip()

    row_matches = lookup_df[lookup_df["Display_Label"] == display_label]
    if row_matches.empty:
        return jsonify({"error": "Restaurant not found in dataset"}), 404

    row = row_matches.iloc[0]
    rest_id = int(row["Restaurant ID"])
    actual_rating = float(row["Aggregate rating"])
    votes_count = int(row["Votes"])
    is_unrated = bool(actual_rating == 0.0 and votes_count == 0)

    # Determine Split Badge: Training Set vs Unseen Test Set
    if rest_id in train_restaurant_ids:
        split_badge = "Training Set (80%)"
        split_type = "train"
    elif rest_id in test_restaurant_ids:
        split_badge = "Unseen Test Set (20%)"
        split_type = "test"
    else:
        split_badge = "Unrated (Excluded from Split)"
        split_type = "unrated"

    # Base features
    base_features = {
        "Country Code": row["Country Code"],
        "Longitude": row["Longitude"],
        "Latitude": row["Latitude"],
        "Average Cost for two": row["Average Cost for two"],
        "Price range": row["Price range"],
        "Votes": votes_count,
        "Num_Cuisines": row["Num_Cuisines"],
        "Has Table booking": row["Has Table booking_num"],
        "Has Online delivery": row["Has Online delivery_num"],
        "Is delivering now": row["Is delivering now_num"],
        "City": row["City"],
        "Currency": row["Currency"],
        "Primary_Cuisine": row["Primary_Cuisine"],
        "Locality": row["Locality_Cleaned"],
    }

    # FEATURE 3: UNRATED RESTAURANT AUTOMATIC SWITCHING
    if is_unrated:
        input_df = prepare_mode2_input(base_features)
        pred_val = float(model_mode2.predict(input_df)[0])
        predicted_rating = round(max(1.0, min(5.0, pred_val)), 2)
        explainers = [explainer_xgb2, explainer_lgb2, explainer_gb2]
        factors = compute_shap_factors(prep2, explainers, input_df, mode_type="mode2", raw_inputs=base_features)
        abs_error = None
        mode_used = "Mode 2 Pre-Launch Model (Automatic Switch for Unrated)"
    else:
        input_df = prepare_mode1_input(base_features)
        pred_val = float(model_mode1.predict(input_df)[0])
        predicted_rating = round(max(1.0, min(5.0, pred_val)), 2)
        explainers = [explainer_xgb1, explainer_lgb1, explainer_gb1]
        factors = compute_shap_factors(prep1, explainers, input_df, mode_type="mode1", raw_inputs=base_features)
        abs_error = round(abs(actual_rating - predicted_rating), 2)
        mode_used = "Mode 1 (Trained with Review Volume)"

    return jsonify({
        "restaurant_name": str(row["Restaurant Name"]),
        "city": str(row["City"]),
        "locality": str(row["Locality"]),
        "cuisines": str(row["Cuisines"]),
        "currency": str(row["Currency"]),
        "cost_for_two": float(row["Average Cost for two"]),
        "price_range": int(row["Price range"]),
        "votes": votes_count,
        "has_table_booking": bool(row["Has Table booking_num"] == 1),
        "has_online_delivery": bool(row["Has Online delivery_num"] == 1),
        "actual_rating": round(actual_rating, 1),
        "predicted_rating": predicted_rating,
        "is_unrated": is_unrated,
        "absolute_error": abs_error,
        "split_badge": split_badge,
        "split_type": split_type,
        "mode_used": mode_used,
        "explain_factors": factors,
    })


@app.route("/api/predict_new", methods=["POST"])
def predict_new():
    payload = request.json or {}
    mode = payload.get("mode", "mode2")

    if mode == "mode1":
        features = {
            "Country Code": payload.get("country_code", 1),
            "Longitude": payload.get("longitude", 77.2195),
            "Latitude": payload.get("latitude", 28.6328),
            "Average Cost for two": payload.get("cost_for_two", 800),
            "Price range": payload.get("price_range", 2),
            "Votes": payload.get("votes", 100),
            "Num_Cuisines": payload.get("num_cuisines", 2),
            "Has Table booking": 1 if payload.get("has_table_booking") else 0,
            "Has Online delivery": 1 if payload.get("has_online_delivery") else 0,
            "Is delivering now": 1 if payload.get("is_delivering_now") else 0,
            "City": payload.get("city", "New Delhi"),
            "Currency": payload.get("currency", "Indian Rupees(Rs.)"),
            "Primary_Cuisine": payload.get("primary_cuisine", "North Indian"),
            "Locality": payload.get("locality", "Other"),
        }
        input_df = prepare_mode1_input(features)
        pred_val = float(model_mode1.predict(input_df)[0])
        model_name = "Mode 1 (Established - Trained WITH Review Volume)"
        expected_mae = mode1_stats["mae"]
        expected_r2 = mode1_stats["r2_score"]
        explainers = [explainer_xgb1, explainer_lgb1, explainer_gb1]
        factors = compute_shap_factors(prep1, explainers, input_df, mode_type="mode1", raw_inputs=features)
    else:
        features = {
            "Country Code": payload.get("country_code", 1),
            "Longitude": payload.get("longitude", 77.2195),
            "Latitude": payload.get("latitude", 28.6328),
            "Average Cost for two": payload.get("cost_for_two", 800),
            "Price range": payload.get("price_range", 2),
            "Num_Cuisines": payload.get("num_cuisines", 2),
            "Has Table booking": 1 if payload.get("has_table_booking") else 0,
            "Has Online delivery": 1 if payload.get("has_online_delivery") else 0,
            "Is delivering now": 1 if payload.get("is_delivering_now") else 0,
            "City": payload.get("city", "New Delhi"),
            "Currency": payload.get("currency", "Indian Rupees(Rs.)"),
            "Primary_Cuisine": payload.get("primary_cuisine", "North Indian"),
            "Locality": payload.get("locality", "Other"),
        }
        input_df = prepare_mode2_input(features)
        pred_val = float(model_mode2.predict(input_df)[0])
        model_name = "Mode 2 (Pre-Launch - Based Purely on Inherent Characteristics)"
        expected_mae = mode2_stats["mae"]
        expected_r2 = mode2_stats["r2_score"]
        explainers = [explainer_xgb2, explainer_lgb2, explainer_gb2]
        factors = compute_shap_factors(prep2, explainers, input_df, mode_type="mode2", raw_inputs=features)

    predicted_rating = round(max(1.0, min(5.0, pred_val)), 2)

    return jsonify({
        "predicted_rating": predicted_rating,
        "model_used": model_name,
        "mode": mode,
        "expected_mae": round(expected_mae, 4),
        "expected_r2": round(expected_r2, 4),
        "explain_factors": factors,
        "inputs": features,
    })


# FEATURE 4: WHAT-IF SIMULATION ENDPOINT
@app.route("/api/what_if_simulate", methods=["POST"])
def what_if_simulate():
    payload = request.json or {}
    base_features = payload.get("base_payload") or payload.get("base_features") or {}

    cost_val = float(payload.get("sim_cost_for_two") or payload.get("cost_for_two") or base_features.get("cost_for_two", 800))
    has_delivery = payload.get("sim_online_delivery") if "sim_online_delivery" in payload else payload.get("has_online_delivery", False)
    has_booking = payload.get("sim_table_booking") if "sim_table_booking" in payload else payload.get("has_table_booking", False)

    features = {
        "Country Code": base_features.get("country_code", 1),
        "Longitude": base_features.get("longitude", 77.2195),
        "Latitude": base_features.get("latitude", 28.6328),
        "Average Cost for two": cost_val,
        "Price range": base_features.get("price_range", 2),
        "Num_Cuisines": base_features.get("num_cuisines", 2),
        "Has Table booking": has_booking,
        "Has Online delivery": has_delivery,
        "Is delivering now": base_features.get("is_delivering_now", 0),
        "City": base_features.get("city", "New Delhi"),
        "Currency": base_features.get("currency", "Indian Rupees(Rs.)"),
        "Primary_Cuisine": base_features.get("primary_cuisine", "North Indian"),
        "Locality": base_features.get("locality", "Other"),
    }

    input_df = prepare_mode2_input(features)
    pred_val = float(model_mode2.predict(input_df)[0])
    simulated_rating = round(max(1.0, min(5.0, pred_val)), 2)

    explainers = [explainer_xgb2, explainer_lgb2, explainer_gb2]
    factors = compute_shap_factors(prep2, explainers, input_df, mode_type="mode2", raw_inputs=features)

    return jsonify({
        "simulated_rating": simulated_rating,
        "cost_for_two": cost_val,
        "has_online_delivery": bool(has_delivery),
        "has_table_booking": bool(has_booking),
        "explain_factors": factors,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
