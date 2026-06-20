

## Tools Used

* ChatGPT

## Where AI Assistance Was Used

* Validation strategy discussion
* Pipeline design review
* Documentation structure

## Actual Prompts Used

1. "Verify the code I have made some changes based on leakeage"
2. "How can I design a safer validation strategy for a scoring model?"
3. "Compare LabelEncoder and OneHotEncoder for categorical variables in tabular ML."
4. " In code they have used the labelencoder istead of Onehotencoder why "
5. " Give me the proper Readme and audit_memo in proper structured way and use lamen terms for uderstanding"

## Suggestions Accepted

* Excluding `defaulted_in_next_12_months` due to potential future leakage.
* Using time-based validation instead of random train-test split.



## Personally Verified

* Leakage reasoning
* Validation split implementation
* Preprocessing pipeline behavior
* Model training execution
* Artifact generation
* Validation score output
