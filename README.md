# credit-risk-default-prediction
# Credit Risk Analytics & Default Prediction


This project examines historical credit-card repayment behaviour, identifies customer segments with elevated observed default rates, and compares machine-learning models for predicting the next-month default indicator.

The dataset records Taiwanese credit-card customers in 2005. The resulting models have not been validated for contemporary lending decisions, production credit scoring, or automated decisions about individuals.

## Project at a glance

| Metric | Result |
| --- | ---: |
| Historical customers | 30,000 |
| Customers labelled as defaulting next month | 6,636 |
| Overall observed default rate | 22.12% |
| Final model | Random Forest |
| Held-out evaluation sample | 6,000 |
| Test ROC-AUC | **0.7742** |
| Test accuracy (30% threshold) | **79.85%** |
| Test precision (30% threshold) | **54.43%** |
| Test recall (30% threshold) | **54.63%** |

## Power BI dashboards

### 1. Portfolio overview

![Portfolio overview](powerbi/screenshots/portfolio_overview.png)

The portfolio page shows overall defaults, observed default rates by recent repayment status, and comparisons across exploratory credit-limit groups. An interactive credit-limit slicer permits segment analysis. The screenshots should show the **unfiltered 30,000-customer portfolio** by default.

### 2. Predictive model performance

![Random Forest model performance](powerbi/screenshots/model_performance.png)

The model page shows the confusion matrix, predicted-probability distribution, observed default rates across predicted-probability bands, and key limitations. These visuals use the **6,000-row test sample**, not the complete portfolio.

## Business questions

1. How is recent repayment status associated with next-month default?
2. How do observed default rates differ by credit-limit segment?
3. Can financial and repayment variables help identify customers with higher historical default risk?
4. What are the trade-offs between detecting defaults and generating false alarms?

## Data

- **Source:** I-Cheng Yeh, *Default of Credit Card Clients*, UCI Machine Learning Repository.
- **Coverage:** 30,000 historical records from Taiwan, using repayment, balance, and payment features from 2005.
- **Target:** `DEFAULT_NEXT_MONTH`, where `1` indicates the dataset's next-month default label and `0` indicates no default.
- **Source citation:** Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0); attribution is required.

See [`data/data_source.md`](data/data_source.md) for download details and how to recreate the analysis-ready CSV.

## Approach

### Excel: exploratory analysis

- Cleaned the source headers and created a 30,000-row structured table.
- Calculated baseline default counts/rates.
- Used PivotTables to compare default rates by most recent repayment status (`PAY_0`).

### SQL (SQLite): segmentation

- Reproduced portfolio and repayment-status summaries using `COUNT`, `SUM`, `AVG`, `GROUP BY`, and `WHERE`.
- Used `CASE WHEN` to create exploratory repayment-delay and credit-limit groups.
- Compared combinations of repayment and credit-limit segments, including each group's share of all observed defaults.

See [`sql/credit_risk_analysis.sql`](sql/credit_risk_analysis.sql).

### Python: modelling and evaluation

- Used a reproducible stratified 80/20 train/test split (24,000/6,000).
- Excluded customer identifiers and demographic columns (`ID`, `SEX`, `AGE`, `EDUCATION`, `MARRIAGE`) from initial model predictors; **this does not prove the model is fair**.
- Applied scaling to numerical predictors and one-hot encoding to repayment-status predictors using a scikit-learn `Pipeline` to prevent preprocessing leakage.
- Compared Logistic Regression and Random Forest on a validation sample.
- Explored classification thresholds using validation data and selected 30% as a *provisional* threshold for an illustrative monitoring/support use case.
- Evaluated discrimination, accuracy, precision, recall, confusion matrices, permutation importance, and probability quality.

See the Colab notebook in [`python/`](python/). For data input, download the original dataset using the link in `data/data_source.md`, prepare a CSV with the cleaned columns, then upload the CSV in Colab when prompted.

## Selected results

### Exploratory findings

- For `PAY_0 = 0`, the observed default rate was **12.81%**, versus **69.14%** for `PAY_0 = 2`.
- Low-credit-limit customers (defined here as credit limit below NT$50,000) had a **36.07%** observed default rate; the high-limit group (NT$200,000 or above) had **15.13%**.
- In the logistic-regression permutation analysis, the most recent repayment status (`PAY_0`) was the strongest individual feature by mean validation ROC-AUC decrease (**0.1297**). Correlated features can complicate interpretation.

### Test-set model comparison

| Metric | Logistic Regression | Random Forest |
| --- | ---: | ---: |
| ROC-AUC | 0.7544 | **0.7742** |
| Accuracy at 30% threshold | **79.95%** | 79.85% |
| Precision at 30% threshold | **55.50%** | 54.43% |
| Recall at 30% threshold | 47.17% | **54.63%** |

**Random Forest confusion matrix at the selected 30% threshold:**

| Actual / predicted | No default | Default |
| --- | ---: | ---: |
| No default | 4,066 | 607 |
| Default | 602 | 725 |

The Random Forest correctly identified **725 of 1,327** test-set defaults while generating **607 false alarms** and missing **602 defaults**. Its validation Brier score was **0.1346** (versus **0.1377** for Logistic Regression). These results illustrate a trade-off, not a deployment-ready decision policy.

## Limitations

- **Historical and geographic scope:** the data represents a particular 2005 Taiwan credit-card dataset; generalisation to current customers is untested.
- **Model error:** 602 of 1,327 defaults were missed at the selected threshold.
- **Fairness:** demographic variables were excluded from model features, but other inputs may still proxy demographic characteristics. Fairness has not been evaluated.
- **Validation:** the test set was viewed during earlier exploratory evaluation; therefore, it should not be described as a fully untouched final benchmark. Stronger claims would require fresh temporal or external holdout data.
- **Calibration:** aggregate calibration checks do not establish that every individual predicted probability is accurate.
- **Outcome and loss:** the dataset's next-month default indicator does not directly measure credit losses or establish an institution's regulatory default definition.

## Repository structure

```text
credit-risk-default-prediction/
├── README.md
├── data/
│   └── data_source.md
├── excel/
│   └── Credit_Risk_Analysis.xlsx
├── sql/
│   └── credit_risk_analysis.sql
├── python/
│   └── Credit_Risk_Default_Prediction.ipynb
└── powerbi/
    ├── Credit_Risk_Dashboard.pbix
    └── screenshots/
        ├── portfolio_overview.png
        └── model_performance.png
```

File names above are suggested conventions; update them if your actual filenames differ. To open the editable dashboard, use Power BI Desktop. To view or rerun the Python model, open the notebook in Google Colab and provide the source data file when prompted.

## Attribution

Dataset: Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. DOI: [10.24432/C55S3H](https://doi.org/10.24432/C55S3H). Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data headers were cleaned and analytical groupings and derived scores were created for this project.
