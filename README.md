

## Setup

Install dependencies:

```bash
pip install pandas scikit-learn xgboost joblib
```

Run:

```bash
python fixed_yogyank_training.py
```

## Generated Files

```text
artifacts/yogyank_pipeline.pkl
```

## What Was Completed

* Audit of original training script
* Leakage review
* Time-based validation
* Missing value handling
* One-hot encoding
* XGBoost baseline model
* Pipeline artifact generation

## What Was Not Completed

* Feature monitoring
* Model explainability report
* Production deployment components

## Assumptions

* `defaulted_in_next_12_months` is not available at scoring time and was excluded.
* Application year can be used to simulate future scoring.
* Feature names accurately describe their contents.

## Validation Approach

Training:

* 2022-2023 data

Validation:

* 2024 data

This approach was selected to better simulate future scoring.

Validation R² Score: 0.7062

## Trust Assessment

The validation approach is more realistic than a random split; however, feature availability assumptions were not verified with domain experts.
