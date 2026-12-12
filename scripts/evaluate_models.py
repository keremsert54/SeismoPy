"""Evaluate a baseline and four regression models on a time-based split.

Run from the project root:
    python scripts/evaluate_models.py

Prints two Markdown tables (all features, and without calendar features)
that you can paste into the README.
"""
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# ---- SETTINGS ---------------------------------------------------------
DATA_PATH = "data/processed/afad_deprem_clean.csv"
DATE_FORMAT = "%m/%d/%Y %I:%M:%S %p"  # e.g. 10/1/2025 8:06:20 PM
TARGET = "Magnitude"
CITY_COL = "Province"
TEST_SIZE = 0.2

BASE_FEATURES = ["Latitude", "Longitude", "Depth"]
CALENDAR_FEATURES = ["Year", "Month", "Day", "Hour"]
# -----------------------------------------------------------------------

df = pd.read_csv(DATA_PATH)
df["Date"] = pd.to_datetime(df["Date"], format=DATE_FORMAT, errors="coerce")
unparsed = int(df["Date"].isna().sum())
df = df.dropna(subset=["Date", TARGET, "Latitude", "Longitude", "Depth"])
df = df.sort_values("Date").reset_index(drop=True)
print(f"Rows used: {len(df)} (dropped {unparsed} rows with unparseable dates)")

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Hour"] = df["Date"].dt.hour
df[CITY_COL] = df[CITY_COL].fillna("Unknown")

# Time-based split: train on the past, test on the future.
split = int(len(df) * (1 - TEST_SIZE))
train, test = df.iloc[:split].copy(), df.iloc[split:].copy()
assert train["Date"].max() <= test["Date"].min(), "Data leakage in split"

# City frequency is computed from the training set only, to avoid leakage.
city_freq = train[CITY_COL].value_counts(normalize=True)
train["City_Freq"] = train[CITY_COL].map(city_freq)
test["City_Freq"] = test[CITY_COL].map(city_freq).fillna(0.0)

print(f"Train: {len(train)} rows ({train['Date'].min().date()} to {train['Date'].max().date()})")
print(f"Test:  {len(test)} rows ({test['Date'].min().date()} to {test['Date'].max().date()})\n")

models = {
    "Baseline (training mean)": DummyRegressor(strategy="mean"),
    "Linear Regression": make_pipeline(StandardScaler(), LinearRegression()),
    "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42),
}

feature_sets = {
    "All features (location, depth, calendar, city frequency)":
        BASE_FEATURES + CALENDAR_FEATURES + ["City_Freq"],
    "Without calendar features (location, depth, city frequency)":
        BASE_FEATURES + ["City_Freq"],
}

for title, features in feature_sets.items():
    print(f"### {title}\n")
    print("| Model | MSE | RMSE | R² |")
    print("|---|---|---|---|")
    for name, model in models.items():
        model.fit(train[features], train[TARGET])
        pred = model.predict(test[features])
        mse = mean_squared_error(test[TARGET], pred)
        print(f"| {name} | {mse:.4f} | {np.sqrt(mse):.4f} | {r2_score(test[TARGET], pred):.4f} |")
    print()