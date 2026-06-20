import pandas as pd
import joblib
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import r2_score

import xgboost as xgb

df = pd.read_csv(
    r"C:\Users\andan\Downloads\farmer_scoring_sample_yogyank_round1.csv"
)


print(df.shape)
print(df.head())



train_df = df[df["application_year"] < 2024]
valid_df = df[df["application_year"] == 2024]

print(train_df.shape)
print(valid_df.shape)

DROP_COLS = [
    "farmer_id",
    "defaulted_in_next_12_months"
]

TARGET = "target_entitlement_score"

X_train = train_df.drop(columns=[TARGET])
y_train = train_df[TARGET]

X_valid = valid_df.drop(columns=[TARGET])
y_valid = valid_df[TARGET]

num_features = [
    "application_year",
    "land_area_acres",
    "historical_repayment_score",
    "annual_income_inr",
    "liability_ratio_pct",
    "rainfall_deviation_pct",
    "ndvi_score"
]

cat_features = [
    "district",
    "crop_type",
    "pm_kisan_status",
    "irrigation_type",
    "land_ownership",
    "soil_type",
    "sales_channel"
]

num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

cat_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
print(num_pipeline)
print(cat_pipeline)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", num_pipeline, num_features),
        ("cat", cat_pipeline, cat_features)
    ]
)
print(preprocessor)

model = xgb.XGBRegressor(
    n_estimators=100,
    max_depth=4,
    random_state=42
)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])
print("Training model...")

pipeline.fit(X_train, y_train)

preds = pipeline.predict(X_valid)

score = r2_score(y_valid, preds)

print(score)

joblib.dump(
    pipeline,
    "artifacts/fixed_yogyank_pipeline.pkl"
)