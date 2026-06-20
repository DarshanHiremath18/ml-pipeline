# Audit Memo - Yogyank Entitlement Score Baseline

## Issues Identified in Original Script

### 1. Business Policy Mixed with Model Training

The original script directly modified the target variable using the PM Kisan business rule:

```python
df.loc[df["pm_kisan_status"] == "No", "target_entitlement_score"] -= 150
```

This mixes business policy with model training and makes it difficult to distinguish model behavior from business rules.

### 2. Potential Data Leakage

The feature `defaulted_in_next_12_months` appears to contain information about future outcomes. Such information would likely not be available at scoring time and may artificially inflate validation performance.

### 3. Validation Strategy

The original script used a random train-test split. For a scoring system, random splitting may not reflect real-world deployment where future applications are scored using historical data.

### 4. Label Encoding of Categorical Variables

The original script used LabelEncoder for categorical variables. This introduces artificial ordering between categories.

### 5. Incomplete Preprocessing Persistence

The model was saved, but preprocessing logic was not saved with the model, creating a risk of inconsistent inference behavior.

## Changes Made

1. Removed the target modification logic.
2. Excluded `defaulted_in_next_12_months` from training.
3. Implemented time-based validation using application year.
4. Replaced LabelEncoder with OneHotEncoder.
5. Added missing-value imputation.
6. Built a unified preprocessing and model pipeline.
7. Saved the complete pipeline artifact.

## Validation Approach

Training Data:

* Application Year < 2024

Validation Data:

* Application Year = 2024

This better simulates future scoring than a random split.

Validation R² Score: 0.7062

## Remaining Limitations

### Not Yet Trusted

Feature definitions and feature availability windows were not provided. Leakage assumptions were made based on column names.

### Future Improvements

With more time, I would perform feature lineage validation with business stakeholders and create formal schema validation and monitoring artifacts.
