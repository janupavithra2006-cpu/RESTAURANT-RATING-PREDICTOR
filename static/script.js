// =========================================================
// RESTAURANT RATING PREDICTOR - TWO-MODE JAVASCRIPT CONTROLLER
// Handles 7s loading animation, tab switching, badges, SHAP factors,
// unrated automatic mode switching, and What-If simulation.
// =========================================================

document.addEventListener("DOMContentLoaded", () => {
    
    // --- 1. EXACT 7-SECOND CINEMATIC INTRO LOADER ---
    const loaderScreen = document.getElementById("loader-screen");
    const loaderFill = document.getElementById("loader-fill");
    const loaderCountdown = document.getElementById("loader-countdown");

    const TOTAL_SECONDS = 7;
    let elapsedMs = 0;
    const intervalMs = 50;

    const timer = setInterval(() => {
        elapsedMs += intervalMs;
        const fraction = Math.min(1, elapsedMs / (TOTAL_SECONDS * 1000));
        loaderFill.style.width = (fraction * 100) + "%";

        const remainingSeconds = Math.max(0, Math.ceil(TOTAL_SECONDS - (elapsedMs / 1000)));
        loaderCountdown.textContent = remainingSeconds + "s";

        if (fraction >= 1) {
            clearInterval(timer);
            setTimeout(() => {
                loaderScreen.classList.add("hidden");
            }, 300);
        }
    }, intervalMs);

    // --- 2. SIDEBAR TAB NAVIGATION (DASHBOARD AT TOP, FEATURES BELOW) ---
    const navItems = document.querySelectorAll(".nav-item");
    const tabPanes = document.querySelectorAll(".tab-pane");
    const sectionTitle = document.getElementById("section-title");
    const sectionDesc = document.getElementById("section-desc");

    const tabDescriptions = {
        "tab-dashboard": {
            title: "Dashboard",
            desc: "Dataset metrics and two-mode regression pipeline performance."
        },
        "tab-existing": {
            title: "Existing Restaurant Comparison",
            desc: "Compare actual ratings from the dataset with Mode 1 predictions (trained with review volume)."
        },
        "tab-new": {
            title: "Predict New Restaurant",
            desc: "Select between Mode 2 (Pre-Launch without votes) or Mode 1 (Established with known votes)."
        },
        "tab-insights": {
            title: "Model Insights",
            desc: "Scientific validation, feature sensitivity and irreducible variance breakdown."
        }
    };

    navItems.forEach(item => {
        item.addEventListener("click", () => {
            const targetTab = item.getAttribute("data-tab");

            navItems.forEach(n => n.classList.remove("active"));
            tabPanes.forEach(p => p.classList.remove("active"));

            item.classList.add("active");
            document.getElementById(targetTab).classList.add("active");

            if (sectionTitle && tabDescriptions[targetTab]) {
                sectionTitle.textContent = tabDescriptions[targetTab].title;
                sectionDesc.textContent = tabDescriptions[targetTab].desc;
            }
        });
    });

    // --- 2B. DASHBOARD MODE TOGGLE (WITH VOTES vs PRE-LAUNCH) ---
    const btnToggleWVotes = document.getElementById("btn-toggle-wvotes");
    const btnTogglePreLaunch = document.getElementById("btn-toggle-prelaunch");
    const boxMode1 = document.getElementById("box-mode1");
    const boxMode2 = document.getElementById("box-mode2");

    if (btnToggleWVotes && btnTogglePreLaunch) {
        btnToggleWVotes.addEventListener("click", () => {
            btnToggleWVotes.classList.add("active");
            btnTogglePreLaunch.classList.remove("active");
            if (boxMode1) boxMode1.classList.add("active");
            if (boxMode2) boxMode2.classList.remove("active");
        });

        btnTogglePreLaunch.addEventListener("click", () => {
            btnTogglePreLaunch.classList.add("active");
            btnToggleWVotes.classList.remove("active");
            if (boxMode2) boxMode2.classList.add("active");
            if (boxMode1) boxMode1.classList.remove("active");
        });
    }

    // Why This Insight pills interactive toggle
    const insightPills = document.querySelectorAll(".insight-filter-pill");
    insightPills.forEach(pill => {
        pill.addEventListener("click", () => {
            insightPills.forEach(p => p.classList.remove("active"));
            pill.classList.add("active");
        });
    });

    // Helper to render SHAP explainability factors
    function renderExplainFactors(containerId, factors) {
        const container = document.getElementById(containerId);
        if (!container) return;
        container.innerHTML = "";

        if (!factors || factors.length === 0) {
            container.innerHTML = '<span style="color:var(--text-muted);font-size:0.85rem;">No factor breakdown available.</span>';
            return;
        }

        factors.forEach(f => {
            const factorName = f.factor || f.factor_name || "Feature";
            const impactSign = f.sign === "+" ? "positive" : (f.sign === "-" ? "negative" : (f.impact_sign || "neutral"));
            const impactVal = Math.abs(f.impact !== undefined ? f.impact : (f.impact_score || 0));
            const signSymbol = f.sign || (impactSign === "positive" ? "+" : "-");
            const detailText = f.detail ? ` (${f.detail})` : "";

            const chip = document.createElement("div");
            chip.className = `factor-chip ${impactSign === 'positive' ? 'factor-pos' : 'factor-neg'}`;

            chip.innerHTML = `
                <div class="factor-title">${factorName}${detailText}</div>
                <div class="factor-impact">${signSymbol}${impactVal.toFixed(2)} ★</div>
            `;
            container.appendChild(chip);
        });
    }

    // --- 3. SEARCH & LOOKUP EXISTING RESTAURANTS (MODE 1) ---
    const searchInput = document.getElementById("restaurant-search");
    const dropdown = document.getElementById("restaurant-dropdown");
    const btnCompare = document.getElementById("btn-compare");
    const existingResult = document.getElementById("existing-result");
    const unratedBanner = document.getElementById("unrated-warning-banner");
    const splitBadge = document.getElementById("res-split-badge");

    let debounceTimer;
    searchInput.addEventListener("input", (e) => {
        clearTimeout(debounceTimer);
        const query = e.target.value.trim();

        debounceTimer = setTimeout(() => {
            fetch(`/api/search_restaurants?q=${encodeURIComponent(query)}`)
                .then(res => res.json())
                .then(data => {
                    dropdown.innerHTML = "";
                    if (data.results && data.results.length > 0) {
                        data.results.forEach(r => {
                            const opt = document.createElement("option");
                            opt.value = r.Display_Label;
                            opt.textContent = r.Display_Label;
                            dropdown.appendChild(opt);
                        });
                    } else {
                        const opt = document.createElement("option");
                        opt.value = "";
                        opt.textContent = "No matches found";
                        dropdown.appendChild(opt);
                    }
                })
                .catch(err => console.error("Search error:", err));
        }, 250);
    });

    btnCompare.addEventListener("click", () => {
        const selected = dropdown.value;
        if (!selected) return;

        btnCompare.textContent = "Evaluating...";
        btnCompare.disabled = true;

        fetch("/api/existing_restaurant", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ display_label: selected })
        })
        .then(res => res.json())
        .then(data => {
            btnCompare.textContent = "Compare Ratings";
            btnCompare.disabled = false;

            if (data.error) {
                alert(data.error);
                return;
            }

            document.getElementById("res-name-heading").textContent = data.restaurant_name.toUpperCase();
            document.getElementById("res-loc").textContent = `${data.locality}, ${data.city}`;
            document.getElementById("res-cui").textContent = data.cuisines;
            document.getElementById("res-cost").textContent = `${data.currency} ${data.cost_for_two.toLocaleString()} (Tier: ${data.price_range}/4)`;
            document.getElementById("res-votes").textContent = data.votes.toLocaleString();

            // FEATURE 1: Split Badge rendering
            splitBadge.className = "split-badge";
            if (data.split_type === "train") {
                splitBadge.classList.add("badge-train");
                splitBadge.innerHTML = "<span>●</span> Training Set (80%)";
            } else if (data.split_type === "test") {
                splitBadge.classList.add("badge-test");
                splitBadge.innerHTML = "<span>●</span> Unseen Test Set (20%)";
            } else {
                splitBadge.classList.add("badge-unrated");
                splitBadge.innerHTML = "<span>●</span> Unrated (Excluded from Split)";
            }

            const actualBox = document.getElementById("res-actual");
            const actualNote = document.getElementById("res-actual-note");
            const predBox = document.getElementById("res-predicted");
            const errorBox = document.getElementById("res-error");

            predBox.textContent = data.predicted_rating.toFixed(2);

            // FEATURE 3: Unrated Restaurant Warning & Automatic Mode Switching
            if (data.is_unrated) {
                unratedBanner.style.display = "block";
                unratedBanner.textContent = data.warning_message || "⚠️ Unrated in dataset (0.0 / 0 votes) — showing Mode 2 Pre-Launch estimate instead.";

                actualBox.textContent = "0.0";
                actualNote.textContent = "⚠️ Unrated (0.0 / 0 votes)";
                errorBox.textContent = "N/A";

                document.getElementById("bar-act-fill").style.width = "0%";
                document.getElementById("bar-act-val").textContent = "0.0 (Unrated in Dataset)";
            } else {
                unratedBanner.style.display = "none";
                actualBox.textContent = data.actual_rating.toFixed(1);
                actualNote.textContent = "Recorded in dataset";
                errorBox.textContent = data.absolute_error.toFixed(2);

                const actPct = (data.actual_rating / 5.0) * 100;
                document.getElementById("bar-act-fill").style.width = actPct + "%";
                document.getElementById("bar-act-val").textContent = data.actual_rating.toFixed(1) + " / 5.0";
            }

            const predPct = (data.predicted_rating / 5.0) * 100;
            document.getElementById("bar-pred-fill").style.width = predPct + "%";
            document.getElementById("bar-pred-val").textContent = data.predicted_rating.toFixed(2) + " / 5.0";

            // FEATURE 2: Render Top 3 SHAP Explainability Factors
            renderExplainFactors("existing-explain-factors", data.explain_factors);

            existingResult.style.display = "block";
            existingResult.scrollIntoView({ behavior: "smooth" });
        })
        .catch(err => {
            btnCompare.textContent = "Compare Ratings";
            btnCompare.disabled = false;
            console.error("Comparison error:", err);
        });
    });

    // --- 4. MODE SWITCHING FOR NEW RESTAURANT PREDICTION ---
    const modeCards = document.querySelectorAll(".mode-card");
    const groupVotes = document.getElementById("group-votes");
    const inpVotes = document.getElementById("inp-votes");
    const formHeading = document.getElementById("form-heading");

    let currentMode = "mode2"; // default pre-launch

    modeCards.forEach(card => {
        card.addEventListener("click", () => {
            modeCards.forEach(c => c.classList.remove("active"));
            card.classList.add("active");

            const radio = card.querySelector("input[type='radio']");
            radio.checked = true;
            currentMode = radio.value;

            if (currentMode === "mode1") {
                groupVotes.style.display = "flex";
                inpVotes.required = true;
                formHeading.textContent = "ESTABLISHED RESTAURANT SPECIFICATIONS (WITH VOTES)";
            } else {
                groupVotes.style.display = "none";
                inpVotes.required = false;
                formHeading.textContent = "PRE-LAUNCH RESTAURANT SPECIFICATIONS (INHERENT CHARACTERISTICS)";
            }
        });
    });

    // --- 5. PREDICT NEW RESTAURANT SUBMIT & WHAT-IF SIMULATION ---
    const newForm = document.getElementById("new-rest-form");
    const newResult = document.getElementById("new-result");
    const newPredVal = document.getElementById("new-pred-val");
    const newPredStars = document.getElementById("new-pred-stars");
    const resModeBadge = document.getElementById("res-mode-badge");
    const resModelDetails = document.getElementById("res-model-details");
    const resDisclaimer = document.getElementById("res-disclaimer");

    // What-If Simulation Elements
    const whatIfSection = document.getElementById("what-if-section");
    const simOnlineDelivery = document.getElementById("sim-online-delivery");
    const simTableBooking = document.getElementById("sim-table-booking");
    const simCostSlider = document.getElementById("sim-cost-slider");
    const simCostLabel = document.getElementById("sim-cost-label");
    const simRatingDisplay = document.getElementById("sim-rating-display");
    const simDeltaBadge = document.getElementById("sim-delta-badge");

    let lastNewPayload = null;
    let basePredictedRating = 0.0;

    newForm.addEventListener("submit", (e) => {
        e.preventDefault();

        const cost = parseFloat(document.getElementById("inp-cost").value);
        const payload = {
            mode: currentMode,
            country_code: parseInt(document.getElementById("inp-country").value),
            city: document.getElementById("inp-city").value,
            locality: document.getElementById("inp-locality").value,
            currency: document.getElementById("inp-currency").value,
            latitude: parseFloat(document.getElementById("inp-lat").value),
            longitude: parseFloat(document.getElementById("inp-lon").value),
            primary_cuisine: document.getElementById("inp-cuisine").value,
            num_cuisines: parseInt(document.getElementById("inp-num-cuisines").value),
            cost_for_two: cost,
            price_range: parseInt(document.getElementById("inp-price-range").value),
            has_table_booking: document.getElementById("inp-booking").checked,
            has_online_delivery: document.getElementById("inp-delivery").checked,
            is_delivering_now: document.getElementById("inp-delivering-now").checked
        };

        if (currentMode === "mode1") {
            payload.votes = parseInt(document.getElementById("inp-votes").value);
        }

        lastNewPayload = { ...payload };

        const submitBtn = newForm.querySelector("button[type='submit']");
        submitBtn.textContent = "Evaluating Pipeline...";
        submitBtn.disabled = true;

        fetch("/api/predict_new", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        })
        .then(res => res.json())
        .then(data => {
            submitBtn.textContent = "Generate Prediction";
            submitBtn.disabled = false;

            const rating = data.predicted_rating;
            basePredictedRating = rating;
            newPredVal.textContent = rating.toFixed(2);

            const fullStars = Math.round(rating);
            let starsStr = "";
            for (let i = 1; i <= 5; i++) {
                starsStr += (i <= fullStars) ? "★" : "☆";
            }
            newPredStars.textContent = starsStr;

            if (data.mode === "mode1") {
                resModeBadge.textContent = "MODE 1: ESTABLISHED RESTAURANT PREDICTION";
                resModelDetails.innerHTML = `Pipeline: <b>Mode 1 (Trained with Review Volume)</b><br>Benchmark Reference: <b>MAE ≈ ${data.expected_mae.toFixed(4)} ★</b> | <b>R² ≈ ${data.expected_r2.toFixed(4)}</b>`;
                resDisclaimer.textContent = "This prediction incorporates historical customer engagement volume (Votes) alongside location, cuisine, pricing, and services.";
                whatIfSection.style.display = "none"; // Simulation primarily tailored for Mode 2 Pre-Launch strategy
            } else {
                resModeBadge.textContent = "MODE 2: PRE-LAUNCH ESTIMATE (NO VOTES ASSUMPTION)";
                resModelDetails.innerHTML = `Pipeline: <b>Mode 2 (Trained WITHOUT Review Volume)</b><br>Benchmark Reference: <b>MAE ≈ ${data.expected_mae.toFixed(4)} ★</b> | <b>R² ≈ ${data.expected_r2.toFixed(4)}</b>`;
                resDisclaimer.textContent = "This prediction is estimated strictly from inherent restaurant characteristics (location, cuisine specialty, pricing tier, and service availability). It represents expected customer reception before reviews accumulate.";
                
                // FEATURE 4: Initialize What-If Simulation
                whatIfSection.style.display = "block";
                simOnlineDelivery.checked = payload.has_online_delivery;
                simTableBooking.checked = payload.has_table_booking;
                
                // Set slider range around entered cost
                const minCost = Math.max(50, Math.round(cost * 0.2));
                const maxCost = Math.max(1000, Math.round(cost * 2.5));
                simCostSlider.min = minCost;
                simCostSlider.max = maxCost;
                simCostSlider.step = cost > 1000 ? 50 : 25;
                simCostSlider.value = cost;
                simCostLabel.textContent = `${payload.currency} ${cost.toLocaleString()}`;
                
                simRatingDisplay.textContent = `${rating.toFixed(2)} ★`;
                simDeltaBadge.textContent = "Baseline (0.00)";
                simDeltaBadge.className = "delta-badge";
            }

            // FEATURE 2: Render Top 3 SHAP Explainability Factors for Mode 2
            renderExplainFactors("new-explain-factors", data.explain_factors);

            newResult.style.display = "block";
            newResult.scrollIntoView({ behavior: "smooth" });
        })
        .catch(err => {
            submitBtn.textContent = "Generate Prediction";
            submitBtn.disabled = false;
            console.error("Prediction error:", err);
        });
    });

    // --- FEATURE 4: WHAT-IF SIMULATION EVENT HANDLERS ---
    let simDebounceTimer;
    function triggerSimulation() {
        if (!lastNewPayload) return;

        const simCost = parseFloat(simCostSlider.value);
        simCostLabel.textContent = `${lastNewPayload.currency} ${simCost.toLocaleString()}`;

        clearTimeout(simDebounceTimer);
        simDebounceTimer = setTimeout(() => {
            const simPayload = {
                base_payload: lastNewPayload,
                sim_online_delivery: simOnlineDelivery.checked,
                sim_table_booking: simTableBooking.checked,
                sim_cost_for_two: simCost
            };

            fetch("/api/what_if_simulate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(simPayload)
            })
            .then(res => res.json())
            .then(simData => {
                if (simData.error) {
                    console.error("Simulation error:", simData.error);
                    return;
                }

                const simRating = simData.simulated_rating;
                simRatingDisplay.textContent = `${simRating.toFixed(2)} ★`;

                const delta = simRating - basePredictedRating;
                const sign = delta >= 0 ? "+" : "";
                simDeltaBadge.textContent = `${sign}${delta.toFixed(2)} ★ vs Baseline`;

                simDeltaBadge.className = "delta-badge";
                if (Math.abs(delta) < 0.02) {
                    simDeltaBadge.style.background = "rgba(161, 161, 170, 0.15)";
                    simDeltaBadge.style.color = "#a1a1aa";
                    simDeltaBadge.style.borderColor = "rgba(161, 161, 170, 0.3)";
                } else if (delta > 0) {
                    simDeltaBadge.classList.add("delta-pos");
                } else {
                    simDeltaBadge.classList.add("delta-neg");
                }
            })
            .catch(err => console.error("Simulation request error:", err));
        }, 150);
    }

    if (simOnlineDelivery && simTableBooking && simCostSlider) {
        simOnlineDelivery.addEventListener("change", triggerSimulation);
        simTableBooking.addEventListener("change", triggerSimulation);
        simCostSlider.addEventListener("input", triggerSimulation);
    }

});
