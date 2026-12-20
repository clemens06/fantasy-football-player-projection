"""
Fantasy football projection pipeline.

load > aggregate to player-seasons > feature engineer > audit features >
walk-forward backtest (2005-2024) > fit final ensemble > project 2025 >
error analysis > one-time 2025 holdout test.

Run download_data.py first to fetch the raw nflverse CSVs into data/raw/.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import TimeSeriesSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

# ============================================================
# 0. SETTINGS
# ============================================================

DATA_DIR = Path(__file__).parent / "data" / "raw"
FIRST_SEASON = 1999
LAST_SEASON = 2025            # last season of data on disk
HOLDOUT_SEASON = 2025         # final test season: never used for training, tuning, or feature decisions
FIRST_BACKTEST_SEASON = 2005  # first season predicted in the walk-forward backtest
ERROR_ANALYSIS_SEASON = 2024  # last backtest season, used for the player-level error tables

POSITIONS = ["WR", "RB", "TE", "QB"]

RIDGE_ALPHAS = [0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]
DEFAULT_XGB_PARAMS = {"max_depth": 3, "learning_rate": 0.05, "reg_lambda": 5.0}
XGB_GRID = {
    "max_depth": [2, 3, 4, 5],
    "learning_rate": [0.01, 0.05, 0.1],
    "reg_lambda": [0.5, 1.0, 5.0],
}


def print_header(title):
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# ============================================================
# 1. LOAD DATA
# ============================================================

frames = [
    pd.read_csv(DATA_DIR / f"stats_player_week_{year}.csv", low_memory=False)
    for year in range(FIRST_SEASON, LAST_SEASON + 1)
]
players_df = pd.read_csv(DATA_DIR / "players.csv", low_memory=False)

nfl_df = pd.concat(frames, ignore_index=True)
nfl_df = nfl_df[nfl_df["season_type"] == "REG"].copy()  # regular season only

# ============================================================
# 2. FILTER BY POSITION
# ============================================================

# Team pass attempts per week, summed from QB rows. Used for target share.
team_attempts = (
    nfl_df[nfl_df["position"] == "QB"]
    .groupby(["season", "week", "team"])["attempts"]
    .sum()
    .reset_index()
    .rename(columns={"attempts": "team_pass_attempts"})
)

raw_position_dfs = {}
for pos_name in POSITIONS:
    pos_df = nfl_df[nfl_df["position"] == pos_name].copy()
    if pos_name != "QB":
        pos_df = pos_df.merge(team_attempts, on=["season", "week", "team"], how="left")
    raw_position_dfs[pos_name] = pos_df

# ============================================================
# 3. CREATE SEASON-LEVEL POSITIONAL DATA
# ============================================================

# IMPORTANT:
# Group by player_id, NOT player_name. player_id is the actual identity of the player.
# This prevents cases like Nathaniel "Tank" Dell appearing as N.Dell and T.Dell
# from becoming separate players.

RECEIVING_AGG = dict(
    games=("game_id", "nunique"),
    carries=("carries", "sum"),
    rushing_yards=("rushing_yards", "sum"),
    rushing_tds=("rushing_tds", "sum"),
    targets=("targets", "sum"),
    receptions=("receptions", "sum"),
    receiving_yards=("receiving_yards", "sum"),
    receiving_tds=("receiving_tds", "sum"),
    fantasy_points=("fantasy_points", "sum"),
    fantasy_points_ppr=("fantasy_points_ppr", "sum"),
    team_pass_attempts=("team_pass_attempts", "sum"),
)

agg_specs = {
    "WR": RECEIVING_AGG,
    "RB": RECEIVING_AGG,
    "TE": RECEIVING_AGG,
    "QB": dict(
        games=("game_id", "nunique"),
        passing_attempts=("attempts", "sum"),
        passing_completions=("completions", "sum"),
        passing_yards=("passing_yards", "sum"),
        passing_tds=("passing_tds", "sum"),
        passing_interceptions=("passing_interceptions", "sum"),
        fantasy_points=("fantasy_points", "sum"),
        fantasy_points_ppr=("fantasy_points_ppr", "sum"),
        rushing_yards=("rushing_yards", "sum"),
        rushing_tds=("rushing_tds", "sum"),
        carries=("carries", "sum"),
    ),
}


def build_season_table(position_df, agg_spec):
    return (
        position_df
        .groupby(["season", "player_id"])
        .agg(**agg_spec)
        .reset_index()
    )


# ============================================================
# 4. ADD OFFICIAL PLAYER INFORMATION + AGE
# ============================================================

player_data = players_df[["gsis_id", "display_name", "birth_date"]].copy()
player_data["birth_date"] = pd.to_datetime(player_data["birth_date"], errors="coerce")


def add_player_info(season_df):
    return (
        season_df
        .merge(player_data, left_on="player_id", right_on="gsis_id", how="left")
        .drop(columns=["gsis_id"])
        .rename(columns={"display_name": "player_name"})
    )


# Peak age and spread of each position's age curve
age_curve_params = {
    "RB": {"peak_age": 25.5, "width": 3.0},
    "WR": {"peak_age": 27.0, "width": 4.0},
    "TE": {"peak_age": 28.0, "width": 4.5},
    "QB": {"peak_age": 29.5, "width": 5.5},
}


def prepare_age_features(df, position):
    df = df.copy()
    peak_age = age_curve_params[position]["peak_age"]
    width = age_curve_params[position]["width"]

    df["season_end"] = pd.to_datetime(df["season"].astype(str) + "-12-31")
    df["age"] = (df["season_end"] - df["birth_date"]).dt.days / 365.25

    # Fill missing age values using a player's own average, then the position median.
    df["age"] = df.groupby("player_id")["age"].transform(lambda x: x.fillna(x.mean()))
    df["age"] = df["age"].fillna(df["age"].median())

    df["age_sq"] = df["age"] ** 2
    df["age_curve"] = np.exp(-((df["age"] - peak_age) ** 2) / (2 * width ** 2))

    prime_low = round(peak_age - 2)
    prime_high = round(peak_age + 2)
    df["prime_age_bonus"] = np.where(df["age"].between(prime_low, prime_high), 1, 0)
    df["post_peak_decline"] = np.maximum(df["age"] - peak_age, 0)

    return df


# ============================================================
# 5. CREATE FEATURES
# ============================================================

def add_rate_features(df):
    df = df.copy()

    # Any raw counting stat present gets a "_per_game" version (e.g. "targets" -> "targets_per_game").
    countable_columns = [
        "targets", "receptions", "receiving_yards", "rushing_yards",
        "rushing_tds", "carries", "passing_attempts", "passing_completions",
        "passing_yards", "passing_tds", "passing_interceptions",
    ]

    for col in countable_columns:
        if col in df.columns:
            df[f"{col}_per_game"] = df[col] / df["games"]

    df["fantasy_points_per_game"] = df["fantasy_points_ppr"] / df["games"]

    # Receiving efficiency stats only apply to positions with targets/receptions
    if {"receptions", "targets"}.issubset(df.columns):
        df["catch_rate"] = df["receptions"] / df["targets"]
    if {"receiving_yards", "targets"}.issubset(df.columns):
        df["yards_per_target"] = df["receiving_yards"] / df["targets"]
    if {"receiving_yards", "receptions"}.issubset(df.columns):
        df["yards_per_reception"] = df["receiving_yards"] / df["receptions"]
    if {"targets", "team_pass_attempts"}.issubset(df.columns):
        df["target_share"] = df["targets"] / df["team_pass_attempts"]

    # Clean up any divide-by-zero or missing-denominator results
    ratio_columns = [
        col for col in df.columns
        if col.endswith("_per_game")
        or col in ["catch_rate", "yards_per_target", "yards_per_reception", "target_share"]
    ]
    df[ratio_columns] = df[ratio_columns].replace([np.inf, -np.inf], np.nan).fillna(0)

    return df


def add_trend_features(df):
    """Previous two-season average and the change from it (computed per player)."""
    df = df.sort_values(["player_id", "season"]).copy()

    df["prev_2yr_avg"] = (
        df.groupby("player_id")["fantasy_points_ppr"]
        .transform(lambda s: s.shift(1).rolling(window=2, min_periods=1).mean())
    )
    df["fantasy_points_change"] = df["fantasy_points_ppr"] - df["prev_2yr_avg"]
    return df


season_tables = {}
for pos_name in POSITIONS:
    season_df = build_season_table(raw_position_dfs[pos_name], agg_specs[pos_name])
    season_df = add_player_info(season_df)
    season_df = prepare_age_features(season_df, pos_name)
    season_df = add_rate_features(season_df)
    season_tables[pos_name] = season_df

# ============================================================
# 6. CREATE NEXT-SEASON TARGET
# ============================================================

def build_model_df(season_df):
    """One row per player-season that has a following season, with that season's PPR points as the target."""
    season_df = season_df.copy()
    season_df["next_season"] = season_df["season"] + 1

    future = (
        season_df[["season", "player_id", "fantasy_points_ppr"]]
        .rename(columns={"season": "next_season", "fantasy_points_ppr": "next_fantasy_points"})
    )
    model_df = season_df.merge(future, on=["next_season", "player_id"], how="inner")
    model_df["previous_fantasy_points"] = model_df["fantasy_points_ppr"]

    model_df = add_trend_features(model_df)

    # No prior seasons means no trend: fill with 0
    model_df["prev_2yr_avg"] = model_df["prev_2yr_avg"].fillna(0)
    model_df["fantasy_points_change"] = model_df["fantasy_points_change"].fillna(0)
    return model_df


position_dfs = {pos_name: build_model_df(season_tables[pos_name]) for pos_name in POSITIONS}

# ============================================================
# 7. DEFINE FEATURES
# ============================================================

# Final pruning pass: keep one representative volume metric per cluster and avoid
# carrying overlapping receiving/volume variables together. Emphasis stays on
# previous production, per-game production, availability (games), and trend behavior.
SHARED_FEATURES = [
    "previous_fantasy_points",
    "fantasy_points_per_game",
    "prev_2yr_avg",
    "fantasy_points_change",
    "games",
    "age_curve",
    "post_peak_decline",
]

pos_feature_map = {
    "WR": ["receiving_yards_per_game", "receiving_tds", "target_share"] + SHARED_FEATURES,
    "RB": ["rushing_yards_per_game", "carries_per_game", "receiving_tds", "target_share"] + SHARED_FEATURES,
    "TE": ["receiving_yards_per_game", "targets_per_game", "receiving_tds", "target_share"] + SHARED_FEATURES,
    "QB": ["passing_yards_per_game", "passing_tds_per_game", "carries_per_game", "rushing_yards_per_game"]
          + SHARED_FEATURES,
}

# ============================================================
# 8. FEATURE ENGINEERING AUDIT
# ============================================================

def feature_audit(df, feature_columns, pos_name, target_col="next_fantasy_points"):
    numeric_df = df[feature_columns + [target_col]].copy()

    feature_summary = []
    for col in feature_columns:
        s = numeric_df[col]
        feature_summary.append({
            "feature": col,
            "missing_rate": float(s.isna().mean()),
            "mean": float(s.mean()) if not s.empty else np.nan,
            "std": float(s.std()) if not s.empty else np.nan,
            "target_corr": float(s.corr(numeric_df[target_col])) if s.notna().any() else np.nan,
        })

    feature_summary_df = pd.DataFrame(feature_summary)
    feature_summary_df["abs_target_corr"] = feature_summary_df["target_corr"].abs()

    highly_correlated_pairs = []
    corr_matrix = numeric_df[feature_columns].corr().abs()
    upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
    for col_i in upper.columns:
        for col_j in upper.index:
            value = upper.loc[col_j, col_i]
            if pd.notna(value) and value > 0.9:
                highly_correlated_pairs.append((col_i, col_j, float(value)))

    zero_variance = [col for col in feature_columns if numeric_df[col].nunique(dropna=True) <= 1]

    print_header(f"FEATURE ENGINEERING AUDIT ({pos_name})")
    print("Top features by absolute correlation to target:")
    print(
        feature_summary_df
        .sort_values("abs_target_corr", ascending=False)
        [["feature", "missing_rate", "target_corr", "abs_target_corr", "std"]]
        .head(20)
        .to_string(index=False)
    )

    print()
    print("Zero-variance or near-constant features:")
    print(zero_variance if zero_variance else "None")

    print()
    print("Highly correlated feature pairs (> 0.9):")
    if highly_correlated_pairs:
        for col_i, col_j, value in highly_correlated_pairs[:20]:
            print(f"  {col_i} vs {col_j}: {value:.3f}")
    else:
        print("None")


print_header("CROSS-SEASON MODEL VALIDATION")

for pos_name, pos_df in position_dfs.items():
    feature_audit(pos_df, pos_feature_map[pos_name], pos_name)

# ============================================================
# 9. MODEL HELPERS
# ============================================================

def make_xgb(params):
    return XGBRegressor(n_estimators=100, subsample=0.8, random_state=42, **params)


def make_ridge():
    return make_pipeline(
        StandardScaler(),
        RidgeCV(alphas=RIDGE_ALPHAS, scoring="neg_mean_absolute_error", cv=TimeSeriesSplit(n_splits=5)),
    )


def tune_xgb(train_df, feature_columns):
    """Grid-search XGBoost on the last training season (inner validation).

    Returns (best_params, best_inner_mae). With fewer than two training seasons
    there is nothing to validate on, so the defaults are returned with an MAE of inf.
    """
    best_params = dict(DEFAULT_XGB_PARAMS)
    best_mae = float("inf")

    training_seasons = sorted(train_df["next_season"].unique())
    if len(training_seasons) < 2:
        return best_params, best_mae

    inner_validation_season = training_seasons[-1]
    inner_train_df = train_df[train_df["next_season"] < inner_validation_season]
    inner_validation_df = train_df[train_df["next_season"] == inner_validation_season]

    X_inner_train = inner_train_df[feature_columns]
    y_inner_train = inner_train_df["next_fantasy_points"]
    X_inner_validation = inner_validation_df[feature_columns]
    y_inner_validation = inner_validation_df["next_fantasy_points"]

    for max_depth in XGB_GRID["max_depth"]:
        for learning_rate in XGB_GRID["learning_rate"]:
            for reg_lambda in XGB_GRID["reg_lambda"]:
                params = {"max_depth": max_depth, "learning_rate": learning_rate, "reg_lambda": reg_lambda}
                candidate = make_xgb(params).fit(X_inner_train, y_inner_train)
                inner_mae = mean_absolute_error(y_inner_validation, candidate.predict(X_inner_validation))
                if inner_mae < best_mae:
                    best_mae = inner_mae
                    best_params = params

    return best_params, best_mae


def fit_final_ensemble(train_df, feature_columns, xgb_params):
    """Final model: unweighted average of Linear, Ridge, and XGBoost."""
    train_df = train_df.sort_values("next_season")  # keeps TimeSeriesSplit in time order
    X = train_df[feature_columns]
    y = train_df["next_fantasy_points"]

    return {
        "linear": LinearRegression().fit(X, y),
        "ridge": make_ridge().fit(X, y),
        "xgb": make_xgb(xgb_params).fit(X, y),
    }


def predict_final_ensemble(models, X):
    return (models["linear"].predict(X) + models["ridge"].predict(X) + models["xgb"].predict(X)) / 3


# ============================================================
# 10. WALK-FORWARD BACKTEST
# ============================================================

# Set the holdout season aside before anything else touches it.
holdout_dfs = {pos: df[df["next_season"] == HOLDOUT_SEASON].copy() for pos, df in position_dfs.items()}
position_dfs = {pos: df[df["next_season"] < HOLDOUT_SEASON].copy() for pos, df in position_dfs.items()}

# For each prediction season Y, train only on rows whose outcome season is before Y,
# and test on rows whose outcome season is Y.
validation_results = []
tuning_results = []

for prediction_season in range(FIRST_BACKTEST_SEASON, HOLDOUT_SEASON):
    for pos_name, pos_df in position_dfs.items():
        feats = pos_feature_map[pos_name]
        train_df = pos_df[pos_df["next_season"] < prediction_season].sort_values("next_season").copy()
        test_df = pos_df[pos_df["next_season"] == prediction_season].copy()

        if train_df.empty or test_df.empty:
            continue

        X_train = train_df[feats]
        y_train = train_df["next_fantasy_points"]
        X_test = test_df[feats]
        y_test = test_df["next_fantasy_points"]

        print(f"--- {prediction_season} {pos_name} ---")

        best_xgb_params, best_xgb_mae = tune_xgb(train_df, feats)

        xgb_predictions = make_xgb(best_xgb_params).fit(X_train, y_train).predict(X_test)
        baseline_predictions = test_df["previous_fantasy_points"]  # "repeat last season"
        linear_predictions = LinearRegression().fit(X_train, y_train).predict(X_test)

        ridge_model = make_ridge().fit(X_train, y_train)
        ridge_predictions = ridge_model.predict(X_test)

        rf_model = RandomForestRegressor(n_estimators=300, max_depth=8, random_state=42, n_jobs=-1)
        rf_predictions = rf_model.fit(X_train, y_train).predict(X_test)

        model_maes = {
            "Baseline": mean_absolute_error(y_test, baseline_predictions),
            "Linear Regression": mean_absolute_error(y_test, linear_predictions),
            "Ridge Regression": mean_absolute_error(y_test, ridge_predictions),
            "Random Forest": mean_absolute_error(y_test, rf_predictions),
            "XGBoost": mean_absolute_error(y_test, xgb_predictions),
            "Ensemble": mean_absolute_error(y_test, (linear_predictions + xgb_predictions) / 2),
        }
        ens_lin_ridge_mae = mean_absolute_error(y_test, (linear_predictions + ridge_predictions) / 2)
        ens_three_mae = mean_absolute_error(
            y_test, (linear_predictions + ridge_predictions + xgb_predictions) / 3
        )

        print("XGBoost parameters:", best_xgb_params)
        print("Ridge alpha:", ridge_model.named_steps["ridgecv"].alpha_)
        for model_name, mae in model_maes.items():
            print(f"{model_name} MAE: {mae:.2f}")
        print(f"Final ensemble (Linear + Ridge + XGBoost) MAE: {ens_three_mae:.2f}")

        best_model_name, best_model_mae = min(model_maes.items(), key=lambda x: x[1])
        print(f"Best model this season: {best_model_name} (MAE: {best_model_mae:.2f})")
        print()

        validation_results.append({
            "season": prediction_season,
            "position": pos_name,
            "linear_mae": model_maes["Linear Regression"],
            "ridge_mae": model_maes["Ridge Regression"],
            "baseline_mae": model_maes["Baseline"],
            "random_forest_mae": model_maes["Random Forest"],
            "xgboost_mae": model_maes["XGBoost"],
            "ensemble_mae": model_maes["Ensemble"],
            "ens_lin_ridge_mae": ens_lin_ridge_mae,
            "ens_three_mae": ens_three_mae,
            "best_model": best_model_name,
            "best_mae": best_model_mae,
        })

        tuning_results.append({
            "season": prediction_season,
            "position": pos_name,
            "xgb_max_depth": best_xgb_params["max_depth"],
            "xgb_learning_rate": best_xgb_params["learning_rate"],
            "xgb_reg_lambda": best_xgb_params["reg_lambda"],
            "tuning_mae": best_xgb_mae,
            "test_mae": model_maes["XGBoost"],
        })

# ============================================================
# 11. XGBoost HYPERPARAMETER SELECTION
# ============================================================

print_header("XGBoost HYPERPARAMETER TUNING")

tuning_df = pd.DataFrame(tuning_results)
print(tuning_df.to_string(index=False))

# Pick each position's final parameters by average inner-validation MAE.
# Rows without an inner validation season (tuning_mae = inf) are skipped.
valid_tuning = tuning_df[np.isfinite(tuning_df["tuning_mae"])]

parameter_scores = (
    valid_tuning
    .groupby(["position", "xgb_max_depth", "xgb_learning_rate", "xgb_reg_lambda"], as_index=False)["tuning_mae"]
    .mean()
    .sort_values(["position", "tuning_mae"])
)

best_final_params = {}
for pos_name in position_dfs:
    position_scores = parameter_scores[parameter_scores["position"] == pos_name]
    if position_scores.empty:
        best_final_params[pos_name] = dict(DEFAULT_XGB_PARAMS)
    else:
        best_row = position_scores.iloc[0]
        best_final_params[pos_name] = {
            "max_depth": int(best_row["xgb_max_depth"]),
            "learning_rate": float(best_row["xgb_learning_rate"]),
            "reg_lambda": float(best_row["xgb_reg_lambda"]),
        }

print()
print("Best params for final model:")
for pos_name, params in best_final_params.items():
    print(f"{pos_name}: {params}")

# ============================================================
# 12. XGBoost FEATURE IMPORTANCE
# ============================================================

print_header("XGBoost FEATURE IMPORTANCE")

for pos_name, pos_df in position_dfs.items():
    feats = pos_feature_map[pos_name]
    model = make_xgb(best_final_params[pos_name]).fit(pos_df[feats], pos_df["next_fantasy_points"])
    importance_df = (
        pd.DataFrame({"feature": feats, "importance": model.feature_importances_})
        .sort_values("importance", ascending=False)
    )
    print()
    print(f"{pos_name} feature importance:")
    print(importance_df.head(20).to_string(index=False))

# ============================================================
# 13. BACKTEST SUMMARY
# ============================================================

print_header("MODEL SUMMARY")

for pos_name, df in position_dfs.items():
    print(f"{pos_name}: {len(df)} training rows, {len(pos_feature_map[pos_name])} features")

summary_df = pd.DataFrame(validation_results)

print()
print(summary_df.head(15))

print()
print("Average best MAE by position:")
print(summary_df.groupby("position")["best_mae"].mean().sort_values())

model_cols = [
    "linear_mae",
    "ridge_mae",
    "baseline_mae",
    "random_forest_mae",
    "xgboost_mae",
    "ensemble_mae",
    "ens_lin_ridge_mae",
    "ens_three_mae",
]

avg_mae_by_model = summary_df[model_cols].mean()

print_header("OVERALL BEST MODEL")
print("Best model by average MAE:", avg_mae_by_model.idxmin())
print("Average MAE:", round(avg_mae_by_model.min(), 2))
print(avg_mae_by_model.round(3))

# How often the final ensemble beat the "repeat last season" baseline
n_seasons = summary_df["season"].nunique()
print()
print(f"Seasons where the final ensemble beat the baseline ({FIRST_BACKTEST_SEASON}-{HOLDOUT_SEASON - 1}):")
for pos_name, pos_summary in summary_df.groupby("position", sort=False):
    wins = int((pos_summary["ens_three_mae"] < pos_summary["baseline_mae"]).sum())
    print(
        f"  {pos_name}: {wins} of {len(pos_summary)}"
        f" (avg MAE {pos_summary['ens_three_mae'].mean():.2f} vs baseline {pos_summary['baseline_mae'].mean():.2f})"
    )
print(f"  ({n_seasons} seasons tested)")

# ============================================================
# 14. GENERATE 2025 PROJECTIONS
# ============================================================

print_header(f"{HOLDOUT_SEASON} PROJECTIONS")

final_models = {
    pos_name: fit_final_ensemble(pos_df, pos_feature_map[pos_name], best_final_params[pos_name])
    for pos_name, pos_df in position_dfs.items()
}


def create_projection_df(season_df, season, position, feature_columns):
    projection_df = season_df.sort_values(["player_id", "season"]).copy()
    projection_df = add_trend_features(projection_df)

    projection_df = projection_df[projection_df["season"] == season].copy()
    projection_df["previous_fantasy_points"] = projection_df["fantasy_points_ppr"]

    projection_df = prepare_age_features(projection_df, position)

    fill_columns = list(dict.fromkeys(["prev_2yr_avg", "fantasy_points_change"] + feature_columns))
    projection_df[fill_columns] = projection_df[fill_columns].replace([np.inf, -np.inf], np.nan).fillna(0)

    return projection_df


for pos_name in POSITIONS:
    feats = pos_feature_map[pos_name]
    projection_df = create_projection_df(season_tables[pos_name], HOLDOUT_SEASON - 1, pos_name, feats)
    projection_df["projected_fantasy_points"] = predict_final_ensemble(final_models[pos_name], projection_df[feats])
    projection_df = projection_df.sort_values("projected_fantasy_points", ascending=False)

    print()
    print(f"Top 20 {pos_name} Projections for {HOLDOUT_SEASON}")
    print(projection_df[["player_name", "age", "projected_fantasy_points"]].head(20).to_string(index=False))

# ============================================================
# 15. 2024 MODEL ERROR ANALYSIS
# ============================================================

def evaluate_position_for_season(model_df, feature_columns, xgb_params, prediction_season):
    train_df = model_df[model_df["next_season"] < prediction_season].sort_values("next_season")
    test_df = model_df[model_df["next_season"] == prediction_season]

    models = fit_final_ensemble(train_df, feature_columns, xgb_params)
    predictions = predict_final_ensemble(models, test_df[feature_columns])

    comparison = test_df[["player_id", "player_name", "next_fantasy_points"]].copy()
    comparison["predicted"] = predictions
    comparison["error"] = comparison["predicted"] - comparison["next_fantasy_points"]
    comparison["absolute_error"] = comparison["error"].abs()
    return comparison


comparisons = {
    pos_name: evaluate_position_for_season(
        position_dfs[pos_name],
        pos_feature_map[pos_name],
        best_final_params[pos_name],
        ERROR_ANALYSIS_SEASON,
    )
    for pos_name in position_dfs
}


def print_error_table(comparisons_by_position, sort_column, ascending, title):
    print_header(title)
    for pos_name, comparison in comparisons_by_position.items():
        print()
        print(pos_name)
        print(
            comparison
            .sort_values(sort_column, ascending=ascending)
            [["player_name", "next_fantasy_points", "predicted", "error"]]
            .head(20)
        )


print_error_table(comparisons, "error", ascending=False, title="BIGGEST OVERPREDICTIONS")
print_error_table(comparisons, "error", ascending=True, title="BIGGEST UNDERPREDICTIONS")
print_error_table(comparisons, "absolute_error", ascending=False, title="LARGEST ABSOLUTE ERRORS")

# ============================================================
# 16. FINAL HOLDOUT TEST (run once; do not tune against this)
# ============================================================

print_header(f"HOLDOUT TEST: {HOLDOUT_SEASON}")

holdout_rows = []
for pos_name, pos_df in position_dfs.items():
    feats = pos_feature_map[pos_name]
    test_df = holdout_dfs[pos_name]
    models = final_models[pos_name]  # trained on every season before the holdout

    y_test = test_df["next_fantasy_points"]
    X_test = test_df[feats]

    holdout_rows.append({
        "position": pos_name,
        "n_players": len(test_df),
        "baseline_mae": mean_absolute_error(y_test, test_df["previous_fantasy_points"]),
        "linear_mae": mean_absolute_error(y_test, models["linear"].predict(X_test)),
        "ridge_mae": mean_absolute_error(y_test, models["ridge"].predict(X_test)),
        "xgboost_mae": mean_absolute_error(y_test, models["xgb"].predict(X_test)),
        "final_ensemble_mae": mean_absolute_error(y_test, predict_final_ensemble(models, X_test)),
    })

print(pd.DataFrame(holdout_rows).round(2).to_string(index=False))
