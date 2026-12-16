# Credit card default analysis

Excel · SQLite · Python · Power BI

I used a public dataset of 30,000 Taiwanese credit card customers to explore which repayment patterns are associated with default and to build a model for predicting the next-month default label. The project started with PivotTables and SQL queries, then moved into Python modelling and Power BI reporting.

The data is from 2005. This is a learning project, not a credit-scoring tool for real lending decisions.

## Dashboards

### Portfolio overview

![Credit risk portfolio overview](powerbi/screenshots/portfolio_overview.png)

This page covers all 30,000 records. It compares observed default rates by recent repayment status and credit limit. The credit-limit filter updates the portfolio counts and repayment chart.

### Model performance

![Random Forest model performance](powerbi/screenshots/model_performance.png)

This page shows results for the 6,000 customers reserved for testing. The confusion matrix, probability distribution and observed default-rate chart use a 30% classification threshold.

## What I found

| Measure | Result |
| --- | ---: |
| Customers in the dataset | 30,000 |
| Customers labelled as defaulting | 6,636 |
| Overall default rate | 22.12% |
| Random Forest test ROC-AUC | 0.7742 |
| Test accuracy at a 30% threshold | 79.85% |
| Test precision | 54.43% |
| Test recall | 54.63% |

Recent repayment status was the strongest feature in the logistic-regression permutation test: shuffling `PAY_0` reduced validation ROC-AUC by about 0.13. For instance, the observed default rate was 12.81% for `PAY_0 = 0` and 69.14% for `PAY_0 = 2`.

In the credit-limit comparison, the low-limit group (below NT$50,000) had a 36.07% default rate, compared with 15.13% for the high-limit group (NT$200,000 or more). These are associations, not evidence that increasing someone's credit limit prevents default.

The Random Forest correctly flagged 725 of 1,327 actual defaults in the test sample. It also produced 607 false alarms and missed 602 defaults. Lowering the threshold from 50% to 30% improved recall, but increased false positives. Logistic Regression's test ROC-AUC was 0.7544, compared with 0.7742 for Random Forest.

## How I built it

- Excel: cleaned the source headers, checked the class distribution, and used PivotTables to compare repayment status and default rates.
- SQL (SQLite): used `GROUP BY`, `CASE WHEN`, aggregates and a subquery to examine repayment history, credit-limit segments and each segment's share of defaults.
- Python: built Logistic Regression and Random Forest models in scikit-learn. I used an 80/20 stratified train/test split, with a validation split inside the training data to compare models and thresholds. I also checked permutation importance, ROC-AUC, precision, recall and probability calibration.
- Power BI: made two report pages, with measures for portfolio default rates and a separate view of test-set model performance.

## Files and how to run them

| Location | Contents |
| --- | --- |
| `excel/credit_risk_analysis.xlsx` | Excel analysis workbook |
| `sql/credit_risk_analysis.sql` | SQLite analysis queries |
| `python/credit_risk_default_prediction.ipynb` | Colab notebook for model training and evaluation |
| `powerbi/credit_risk_dashboard.pbit` | Power BI report template (not a `.pbix` data file) |
| `powerbi/screenshots/` | Both completed dashboard pages |
| `data/data_source.md` | Dataset source, attribution and preparation steps |

To reproduce the analysis, start with [`data/data_source.md`](data/data_source.md). Download the UCI dataset, clean the column headings as described, and save `credit_risk_data.csv`. Import the CSV into SQLite as `credit_clients` to run the SQL script. Open the notebook in Google Colab and upload that CSV when prompted. The Power BI `.pbit` file is a template: opening it may require reconnecting its source queries to your local portfolio CSV and the scored test CSV exported by the notebook.

## Limitations

The customers and outcomes come from one historical Taiwanese dataset. The results might not hold for current customers or a different lender. The model excludes demographic columns from its predictors, but that alone does not establish fairness; other variables may act as proxies. The data also reports a next-month default indicator, not actual credit losses.

I used the test set earlier while learning model evaluation, so the final comparison should not be treated as a fully untouched benchmark. A production model would need new out-of-time data, stability and fairness checks, and a clear assessment of how false positives and missed defaults affect customers.

## Data source

Yeh, I. (2009). *Default of Credit Card Clients*. UCI Machine Learning Repository. [Dataset DOI](https://doi.org/10.24432/C55S3H) · [UCI dataset page](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients). Data licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
