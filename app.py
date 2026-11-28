"""
Restaurant Rating Predictor - Cinematic & Classic Luxury Edition
Uses the exact same pre-trained Random Forest Pipeline and lookup data
from task1_predict_ratings.py without changing model logic.
"""

import os
import time
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="L'Étoile | Restaurant Rating Predictor",
    page_icon="🍷",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CINEMATIC & CLASSIC LUXURY CSS STYLING ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700;900&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

    /* Global Dark Cinematic Theme */
    .stApp {
        background: radial-gradient(circle at 50% 0%, #17120e 0%, #0c0a09 50%, #050403 100%) !important;
        color: #f3efe6 !important;
        font-family: 'Inter', sans-serif !important;
    }

    /* Headings font */
    h1, h2, h3, .cinematic-title {
        font-family: 'Cinzel', serif !important;
        letter-spacing: 1.5px !important;
    }
    
    .serif-accent {
        font-family: 'Playfair Display', serif !important;
        font-style: italic;
    }

    /* Cinematic Hero Banner */
    .hero-banner {
        position: relative;
        background: linear-gradient(180deg, rgba(12, 10, 9, 0.4) 0%, rgba(12, 10, 9, 0.95) 100%),
                    url('https://images.unsplash.com/photo-1544025162-d76694265947?w=1600&q=85') center/cover no-repeat;
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-radius: 16px;
        padding: 4rem 2.5rem;
        margin-bottom: 2.5rem;
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.7), inset 0 0 80px rgba(0, 0, 0, 0.8);
        text-align: center;
    }

    .hero-tag {
        display: inline-block;
        padding: 0.35rem 1.2rem;
        background: rgba(212, 175, 55, 0.15);
        border: 1px solid #d4af37;
        border-radius: 30px;
        color: #f6e05e;
        font-family: 'Cinzel', serif;
        font-size: 0.75rem;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }

    .hero-banner h1 {
        color: #fdfbf7 !important;
        font-size: 3rem !important;
        font-weight: 800 !important;
        margin-bottom: 0.6rem !important;
        text-shadow: 0 4px 15px rgba(0, 0, 0, 0.9);
    }

    .hero-banner p {
        color: #d1c7bd !important;
        font-size: 1.2rem !important;
        max-width: 680px;
        margin: 0 auto !important;
        line-height: 1.6;
    }

    /* Gold Ambient Glow Divider */
    .gold-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent 0%, #d4af37 50%, transparent 100%);
        margin: 2rem 0;
        opacity: 0.6;
    }

    /* Cinematic Cards */
    .cinema-card {
        background: rgba(26, 21, 18, 0.75);
        border: 1px solid rgba(212, 175, 55, 0.25);
        border-radius: 14px;
        padding: 1.8rem 1.5rem;
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .cinema-card:hover {
        transform: translateY(-4px);
        border-color: rgba(212, 175, 55, 0.6);
        box-shadow: 0 12px 35px rgba(212, 175, 55, 0.15);
    }

    .stat-number {
        font-family: 'Cinzel', serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #d4af37;
        margin-bottom: 0.2rem;
    }

    .stat-label {
        font-size: 0.85rem;
        color: #a89f91;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }

    /* Rating Plaque */
    .rating-plaque {
        background: linear-gradient(145deg, #1f1915, #14100d);
        border: 2px solid #d4af37;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 8px 25px rgba(0,0,0,0.6), inset 0 0 15px rgba(212, 175, 55, 0.1);
    }

    .rating-score-huge {
        font-family: 'Cinzel', serif;
        font-size: 3.2rem;
        font-weight: 900;
        color: #f7df94;
        text-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
        line-height: 1;
        margin: 0.5rem 0;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: #0f0d0b !important;
        border-right: 1px solid rgba(212, 175, 55, 0.2) !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #d1c7bd;
    }

    /* Custom Form & Input aesthetic */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div {
        background-color: #171310 !important;
        color: #f3efe6 !important;
        border: 1px solid rgba(212, 175, 55, 0.3) !important;
        border-radius: 8px !important;
    }

    /* Form Buttons */
    .stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #d4af37 0%, #aa8214 100%) !important;
        color: #0c0a09 !important;
        font-family: 'Cinzel', serif !important;
        font-weight: 700 !important;
        letter-spacing: 2px !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.75rem 2rem !important;
        box-shadow: 0 4px 20px rgba(212, 175, 55, 0.3) !important;
        transition: all 0.25s ease-in-out !important;
    }
    .stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 6px 25px rgba(212, 175, 55, 0.5) !important;
        color: #000 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- SPLASH / LOADING SCREEN SIMULATION ON FIRST VISIT ---
if "has_loaded" not in st.session_state:
    st.session_state["has_loaded"] = True
    splash_holder = st.empty()
    with splash_holder.container():
        st.markdown(
            """
            <div style="text-align: center; padding: 10rem 2rem;">
                <div style="font-family: 'Cinzel', serif; font-size: 1.2rem; letter-spacing: 5px; color: #d4af37; text-transform: uppercase;">
                    Gastronomic Intelligence Engine
                </div>
                <div style="font-family: 'Cinzel', serif; font-size: 3.5rem; font-weight: 800; color: #fdfbf7; margin: 1rem 0;">
                    L'ÉTOILE PREDICTOR
                </div>
                <p style="font-family: 'Playfair Display', serif; font-style: italic; color: #a89f91; font-size: 1.2rem;">
                    Awakening the Random Forest Ensemble & Machine Learning Pipeline...
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        progress_bar = st.progress(0)
        for pct in range(1, 101, 20):
            time.sleep(0.04)
            progress_bar.progress(pct)
        time.sleep(0.1)
    splash_holder.empty()


# --- RESOURCE CACHING ---
@st.cache_resource(show_spinner="Initializing Intelligence Engine...")
def load_assets():
    model_path = "restaurant_model.pkl"
    data_path = "restaurant_data.pkl"

    if not os.path.exists(model_path) or not os.path.exists(data_path):
        return None, None, "Saved pipeline files missing. Please run `task1_predict_ratings.py`."

    try:
        model = joblib.load(model_path)
        bundle = joblib.load(data_path)
        return model, bundle, None
    except Exception as e:
        return None, None, str(e)


model, bundle, error_msg = load_assets()

if error_msg:
    st.error(f"❌ {error_msg}")
    st.info("Execute: `python task1_predict_ratings.py` in your terminal to generate required model artifacts.")
    st.stop()

lookup_df = bundle["lookup_df"]
top_cuisines = bundle["top_cuisines"]
top_localities = bundle["top_localities"]
cities = bundle["cities"]
currencies = bundle["currencies"]
stats = bundle["dataset_stats"]
eval_metrics = bundle["evaluation_metrics"]


def prepare_input_dataframe(raw_inputs):
    """Formats raw inputs into exact ColumnTransformer expected columns."""
    loc = raw_inputs.get("Locality", "Other")
    cleaned_locality = loc if loc in top_localities else "Other"

    prim_cuis = raw_inputs.get("Primary_Cuisine", "Other")
    cleaned_primary = prim_cuis if prim_cuis in top_cuisines else "Other"

    data = {
        "Country Code": [int(raw_inputs["Country Code"])],
        "Longitude": [float(raw_inputs["Longitude"])],
        "Latitude": [float(raw_inputs["Latitude"])],
        "Average Cost for two": [float(raw_inputs["Average Cost for two"])],
        "Price range": [int(raw_inputs["Price range"])],
        "Votes": [int(raw_inputs["Votes"])],
        "Num_Cuisines": [int(raw_inputs["Num_Cuisines"])],
        "Has Table booking": [int(raw_inputs["Has Table booking"])],
        "Has Online delivery": [int(raw_inputs["Has Online delivery"])],
        "Is delivering now": [int(raw_inputs["Is delivering now"])],
        "City": [str(raw_inputs["City"])],
        "Currency": [str(raw_inputs["Currency"])],
        "Primary_Cuisine": [cleaned_primary],
        "Locality_Cleaned": [cleaned_locality],
    }
    return pd.DataFrame(data)


# --- HERO BANNER ---
st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-tag">Culinary Analytics • Random Forest Pipeline</div>
        <h1>DISCOVER RESTAURANT RATINGS</h1>
        <p class="serif-accent">
            A classic, cinematic machine learning platform decoding gastronomic prestige through spatial intelligence and customer sentiment.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown(
        """
        <div style="text-align: center; padding: 1rem 0;">
            <div style="font-family: 'Cinzel', serif; font-size: 1.4rem; font-weight: 700; color: #d4af37; letter-spacing: 2px;">
                L'ÉTOILE
            </div>
            <div style="font-size: 0.75rem; color: #8c827a; letter-spacing: 2px; text-transform: uppercase;">
                Fine Dining ML
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

    page = st.radio(
        "SELECT DESTINATION",
        [
            "🏛️ The Grand Overview",
            "🔍 Vintage Archives (Existing)",
            "✨ Culinary Genesis (New)",
            "📜 Intelligence Ledger (Insights)",
        ],
        index=0,
    )

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div style="background: rgba(212, 175, 55, 0.08); border: 1px solid rgba(212, 175, 55, 0.25); border-radius: 8px; padding: 1rem;">
            <div style="font-family: 'Cinzel', serif; font-size: 0.8rem; color: #d4af37; margin-bottom: 0.5rem;">
                ENSEMBLE ARCHITECTURE
            </div>
            <div style="font-size: 0.85rem; color: #d1c7bd;">
                <b>Model:</b> {eval_metrics['model_name']}<br>
                <b>MAE:</b> <span style="color:#d4af37;">{eval_metrics['mae']:.3f} ★</span><br>
                <b>RMSE:</b> {eval_metrics['rmse']:.3f}<br>
                <b>R² Score:</b> {eval_metrics['r2_score']:.3f}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# SEPARATE PAGE 1: THE GRAND OVERVIEW (DASHBOARD)
# =========================================================
if page == "🏛️ The Grand Overview":
    st.markdown('<h2 class="cinematic-title">🏛️ The Grand Overview</h2>', unsafe_allow_html=True)
    st.markdown("<p style='color:#a89f91; font-size:1.05rem;'>Comprehensive baseline metrics captured across global dining establishments.</p>", unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""
            <div class="cinema-card">
                <div class="stat-number">{stats['total_restaurants']:,}</div>
                <div class="stat-label">Total Establishments</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="cinema-card">
                <div class="stat-number">{stats['rated_restaurants']:,}</div>
                <div class="stat-label">Active Customer Reviews</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="cinema-card">
                <div class="stat-number">{stats['average_rating']:.2f} ★</div>
                <div class="stat-label">Global Star Average</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="cinema-card">
                <div class="stat-number">{stats['unrated_restaurants']:,}</div>
                <div class="stat-label">Unrated / Zero Reviews</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

    # Performance Metrics
    st.markdown('<h3 class="cinematic-title">Ensemble Validation Metrics</h3>', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Mean Absolute Error (MAE)", f"{eval_metrics['mae']:.3f} ★", "±0.24 star accuracy")
    m2.metric("Root Mean Squared Error (RMSE)", f"{eval_metrics['rmse']:.3f}")
    m3.metric("Mean Squared Error (MSE)", f"{eval_metrics['mse']:.3f}")
    m4.metric("Variance Explained (R²)", f"{eval_metrics['r2_score']:.3f}", "Robust generalizability")

    # Dark Cinematic Chart
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown('<h3 class="cinematic-title">Empirical Rating Distribution</h3>', unsafe_allow_html=True)

    rating_counts = lookup_df[lookup_df["Aggregate rating"] > 0]["Aggregate rating"].value_counts().sort_index()
    fig = go.Figure(
        data=[
            go.Bar(
                x=rating_counts.index,
                y=rating_counts.values,
                marker=dict(
                    color=rating_counts.values,
                    colorscale=[[0, "#4a1c18"], [0.5, "#996515"], [1.0, "#d4af37"]],
                    line=dict(color="#1a140e", width=1),
                ),
            )
        ]
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20, 16, 13, 0.6)",
        font=dict(color="#d1c7bd", family="Inter"),
        xaxis=dict(title="Star Rating (1.8 to 4.9)", gridcolor="rgba(212, 175, 55, 0.1)"),
        yaxis=dict(title="Establishment Count", gridcolor="rgba(212, 175, 55, 0.1)"),
        margin=dict(l=20, r=20, t=30, b=20),
        height=380,
    )
    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# SEPARATE PAGE 2: VINTAGE ARCHIVES (EXISTING RESTAURANT)
# =========================================================
elif page == "🔍 Vintage Archives (Existing)":
    st.markdown('<h2 class="cinematic-title">🔍 Vintage Archives: Actual vs. Predicted</h2>', unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#a89f91; font-size:1.05rem;'>Search any historical restaurant in the dataset to inspect the model's predictive precision against recorded customer ratings.</p>",
        unsafe_allow_html=True,
    )

    query = st.text_input("🔎 Search by Restaurant Name (e.g. 'Barbeque Nation', 'Ooma', 'Farzi Cafe'):", "")
    if query.strip():
        matches = lookup_df[lookup_df["Restaurant Name"].str.contains(query.strip(), case=False, na=False)]
    else:
        matches = lookup_df.head(150)

    if len(matches) == 0:
        st.warning(f"No records discovered for '{query}'. Please try another culinary query.")
    else:
        selected_label = st.selectbox(
            f"Select Restaurant Archive ({len(matches)} matches discovered):",
            matches["Display_Label"].tolist(),
        )

        row = lookup_df[lookup_df["Display_Label"] == selected_label].iloc[0]
        actual_rating = float(row["Aggregate rating"])
        is_unrated = actual_rating == 0.0

        # Feed exact features through pipeline
        features = {
            "Country Code": row["Country Code"],
            "Longitude": row["Longitude"],
            "Latitude": row["Latitude"],
            "Average Cost for two": row["Average Cost for two"],
            "Price range": row["Price range"],
            "Votes": row["Votes"],
            "Num_Cuisines": row["Num_Cuisines"],
            "Has Table booking": row["Has Table booking_num"],
            "Has Online delivery": row["Has Online delivery_num"],
            "Is delivering now": row["Is delivering now_num"],
            "City": row["City"],
            "Currency": row["Currency"],
            "Primary_Cuisine": row["Primary_Cuisine"],
            "Locality": row["Locality_Cleaned"],
        }
        in_df = prepare_input_dataframe(features)
        pred_rating = float(model.predict(in_df)[0])
        pred_rating = max(1.0, min(5.0, pred_rating))

        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

        col_meta, col_act, col_pred = st.columns([1.4, 1, 1])

        with col_meta:
            st.markdown(f"### 🍷 **{row['Restaurant Name']}**")
            st.markdown(f"📍 **Location:** {row['Locality']}, {row['City']}")
            st.markdown(f"🥘 **Cuisine Repertory:** {row['Cuisines']}")
            st.markdown(f"💳 **Average Cost:** {row['Currency']} {row['Average Cost for two']:,} *(Tier: {row['Price range']}/4)*")
            st.markdown(f"🗳️ **Recorded Review Votes:** {row['Votes']:,}")
            st.markdown(
                f"🛎️ **Services:** Booking ({'Yes' if row['Has Table booking_num'] else 'No'}) • Delivery ({'Yes' if row['Has Online delivery_num'] else 'No'})"
            )

        with col_act:
            st.markdown(
                f"""
                <div class="rating-plaque">
                    <div style="font-family:'Cinzel',serif; font-size:0.85rem; color:#a89f91; letter-spacing:2px;">ACTUAL RATING</div>
                    <div class="rating-score-huge" style="color: {'#d4af37' if not is_unrated else '#6b7280'};">
                        {f'{actual_rating:.1f}' if not is_unrated else '0.0'}
                    </div>
                    <div style="color:#d1c7bd; font-size:0.9rem;">
                        {'★ Real Customer Score' if not is_unrated else '⚠️ Not Rated in Dataset'}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col_pred:
            st.markdown(
                f"""
                <div class="rating-plaque" style="border-color:#eab308;">
                    <div style="font-family:'Cinzel',serif; font-size:0.85rem; color:#a89f91; letter-spacing:2px;">MODEL PREDICTION</div>
                    <div class="rating-score-huge" style="color:#fef08a;">
                        {pred_rating:.2f}
                    </div>
                    <div style="color:#d1c7bd; font-size:0.9rem;">
                        ★ Random Forest Regression
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        if not is_unrated:
            abs_err = abs(actual_rating - pred_rating)
            st.markdown(
                f"""
                <div style="margin: 1.5rem 0; padding: 1rem 1.5rem; background: rgba(212, 175, 55, 0.08); border-left: 4px solid #d4af37; border-radius: 6px;">
                    <span style="font-family:'Cinzel',serif; color:#d4af37; font-weight:700;">PREDICTION ACCURACY:</span>
                    <span style="color:#f3efe6; font-size:1.05rem; margin-left: 0.5rem;">
                        Absolute Deviation: <b>|{actual_rating:.1f} - {pred_rating:.2f}| = {abs_err:.2f} stars</b>
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            fig_bar = go.Figure(
                data=[
                    go.Bar(
                        name="Actual Rating",
                        x=["Rating Assessment"],
                        y=[actual_rating],
                        marker_color="#b91c1c",
                        text=[f"{actual_rating:.1f} ★"],
                        textposition="auto",
                    ),
                    go.Bar(
                        name="Model Prediction",
                        x=["Rating Assessment"],
                        y=[pred_rating],
                        marker_color="#d4af37",
                        text=[f"{pred_rating:.2f} ★"],
                        textposition="auto",
                    ),
                ]
            )
            fig_bar.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(20, 16, 13, 0.6)",
                font=dict(color="#d1c7bd", family="Inter"),
                yaxis=dict(range=[0, 5.2], title="Stars (0 to 5)", gridcolor="rgba(212, 175, 55, 0.1)"),
                height=320,
                barmode="group",
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.warning("Establishment possesses 0 votes and an actual rating of 0.0 ('Not rated'). The predicted rating reflects expected performance given its location, cuisine and pricing characteristics.")


# =========================================================
# SEPARATE PAGE 3: CULINARY GENESIS (NEW RESTAURANT)
# =========================================================
elif page == "✨ Culinary Genesis (New)":
    st.markdown('<h2 class="cinematic-title">✨ Culinary Genesis: Predict New Restaurant</h2>', unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#a89f91; font-size:1.05rem;'>Configure the physical and operational parameters of an unreleased dining venture to forecast its customer rating.</p>",
        unsafe_allow_html=True,
    )

    with st.form("genesis_prediction_form"):
        st.markdown('<h4 class="cinematic-title" style="color:#d4af37; margin-bottom:1rem;">1. Geographic Provenance</h4>', unsafe_allow_html=True)
        g1, g2, g3 = st.columns(3)
        with g1:
            country_code = st.number_input("Country Code", min_value=1, max_value=300, value=1)
            city = st.selectbox("City", cities, index=cities.index("New Delhi") if "New Delhi" in cities else 0)
        with g2:
            lat = st.number_input("Latitude", value=28.6328, format="%.6f")
            lon = st.number_input("Longitude", value=77.2195, format="%.6f")
        with g3:
            loc_options = ["Other"] + [l for l in top_localities if l != "Other"]
            locality = st.selectbox("Locality", loc_options)
            currency = st.selectbox("Currency", currencies, index=currencies.index("Indian Rupees(Rs.)") if "Indian Rupees(Rs.)" in currencies else 0)

        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
        st.markdown('<h4 class="cinematic-title" style="color:#d4af37; margin-bottom:1rem;">2. Gastronomic Composition</h4>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            cui_options = [c for c in top_cuisines if c != "Other"] + ["Other"]
            primary_cuisine = st.selectbox("Primary Signature Cuisine", cui_options, index=0)
        with c2:
            num_cuisines = st.number_input("Diversity of Cuisines Offered", min_value=1, max_value=12, value=2)

        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
        st.markdown('<h4 class="cinematic-title" style="color:#d4af37; margin-bottom:1rem;">3. Economics & Engagement</h4>', unsafe_allow_html=True)
        e1, e2, e3 = st.columns(3)
        with e1:
            cost = st.number_input("Average Cost for Two", min_value=1.0, max_value=200000.0, value=1200.0, step=100.0)
        with e2:
            price_range = st.select_slider("Affordability Tier (Price Range)", options=[1, 2, 3, 4], value=3)
        with e3:
            votes = st.number_input("Anticipated Customer Votes", min_value=0, max_value=25000, value=350, step=25)

        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
        st.markdown('<h4 class="cinematic-title" style="color:#d4af37; margin-bottom:1rem;">4. Concierge & Delivery Logistics</h4>', unsafe_allow_html=True)
        s1, s2, s3 = st.columns(3)
        with s1:
            booking = st.radio("Table Reservation Service?", ["No", "Yes"], horizontal=True)
        with s2:
            delivery = st.radio("Online Delivery Available?", ["No", "Yes"], horizontal=True)
        with s3:
            delivering_now = st.radio("Currently Active Delivery?", ["No", "Yes"], horizontal=True)

        st.markdown("<br>", unsafe_allow_html=True)
        submit_btn = st.form_submit_button("🔮 SYNTHESIZE PREDICTED RATING", use_container_width=True)

    if submit_btn:
        inputs = {
            "Country Code": country_code,
            "Longitude": lon,
            "Latitude": lat,
            "Average Cost for two": cost,
            "Price range": price_range,
            "Votes": votes,
            "Num_Cuisines": num_cuisines,
            "Has Table booking": 1 if booking == "Yes" else 0,
            "Has Online delivery": 1 if delivery == "Yes" else 0,
            "Is delivering now": 1 if delivering_now == "Yes" else 0,
            "City": city,
            "Currency": currency,
            "Primary_Cuisine": primary_cuisine,
            "Locality": locality,
        }
        df_pred_in = prepare_input_dataframe(inputs)
        predicted_score = float(model.predict(df_pred_in)[0])
        predicted_score = max(1.0, min(5.0, predicted_score))

        st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

        res_col1, res_col2 = st.columns([1, 1.4])

        with res_col1:
            st.markdown(
                f"""
                <div class="rating-plaque" style="padding: 2.2rem 1.5rem;">
                    <div style="font-family:'Cinzel',serif; font-size:0.85rem; color:#a89f91; letter-spacing:2px;">FORECASTED RATING</div>
                    <div class="rating-score-huge" style="color:#f7df94; font-size: 3.8rem;">
                        {predicted_score:.2f}
                    </div>
                    <div style="color:#d4af37; font-family:'Cinzel',serif; font-size:1.1rem; margin-top:0.4rem;">
                        {'★ Haute Cuisine / Stellar' if predicted_score >= 4.0 else '★ Distinguished' if predicted_score >= 3.0 else '★ Modest'}
                    </div>
                    <p style="color:#a89f91; font-size:0.85rem; margin-top:1rem; line-height:1.5;">
                        Generated via the trained Random Forest ensemble based on historical dining vectors.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with res_col2:
            fig_gauge = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=predicted_score,
                    domain={"x": [0, 1], "y": [0, 1]},
                    title={"text": "Prestige Index Gauge", "font": {"family": "Cinzel", "size": 18, "color": "#f3efe6"}},
                    gauge={
                        "axis": {"range": [1, 5], "tickwidth": 1, "tickcolor": "#d4af37"},
                        "bar": {"color": "#d4af37"},
                        "bgcolor": "rgba(20, 16, 13, 0.8)",
                        "borderwidth": 1,
                        "bordercolor": "rgba(212, 175, 55, 0.4)",
                        "steps": [
                            {"range": [1, 2.5], "color": "#2a1210"},
                            {"range": [2.5, 3.5], "color": "#3d2b0e"},
                            {"range": [3.5, 4.3], "color": "#544114"},
                            {"range": [4.3, 5.0], "color": "#8c701e"},
                        ],
                    },
                )
            )
            fig_gauge.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#f3efe6"),
                height=280,
                margin=dict(l=20, r=20, t=30, b=20),
            )
            st.plotly_chart(fig_gauge, use_container_width=True)


# =========================================================
# SEPARATE PAGE 4: INTELLIGENCE LEDGER (INSIGHTS)
# =========================================================
elif page == "📜 Intelligence Ledger (Insights)":
    st.markdown('<h2 class="cinematic-title">📜 Intelligence Ledger: Feature Importance</h2>', unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#a89f91; font-size:1.05rem;'>Mathematical breakdown of factors dictating restaurant ratings according to Mean Decrease in Impurity (MDI).</p>",
        unsafe_allow_html=True,
    )

    img_path = "task1_feature_importance.png"
    if os.path.exists(img_path):
        st.image(img_path, caption="Top Influential Factors on Restaurant Ratings", use_container_width=True)

    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div style="background: rgba(26, 21, 18, 0.8); border: 1px solid rgba(212, 175, 55, 0.25); border-radius: 12px; padding: 2rem;">
            <h3 style="font-family:'Cinzel',serif; color:#d4af37; margin-top:0;">Key Strategic Insights</h3>
            <ul style="color:#d1c7bd; font-size:1rem; line-height: 1.8;">
                <li><b>The Primacy of Engagement (55.4%):</b> Customer voting volume is by far the single greatest indicator of a restaurant's rating strength. High review frequency reflects consistent operational patronage.</li>
                <li><b>Spatial Determinism (19.3%):</b> Geographical coordinates (Longitude & Latitude) dictate baseline ratings. Thriving culinary epicenters systematically outscore isolated ventures.</li>
                <li><b>Culinary Pricing & Tier:</b> Average cost for two and price tier (1 to 4) represent significant prestige weighting, confirming that fine dining experiences generally secure elevated scores.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
