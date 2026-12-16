# Credit card default analysis

Excel · SQLite · Python · Power BI

I used a public dataset of 30,000 Taiwanese credit-card clients to understand which historical repayment patterns are associated with next-month default and to compare two predictive models. I started with Excel and SQL, then built Logistic Regression and Random Forest models in Python and presented the results in Power BI.

The dataset describes 2005 accounts. This is a portfolio project, not a tool for making real credit or lending decisions.

## Dashboards

### Portfolio overview

![Credit risk portfolio overview](powerbi/screenshots/portfolio_overview.png)

The first page covers all 30,000 records. It compares observed default rates by recent repayment status and credit-limit segment. The dropdown allows the reader to inspect a subset of customers.

### Model performance

![Random Forest model performance](powerbi/screenshots/model_performance.png)

The second page covers the 6,000-record test sample. It shows the confusion matrix, the distribution of predicted default probabilities and the observed default rate within each predicted-risk band. The dashboard uses a 30% decision threshold.

## Key results

| Measure | Result |
| --- | ---: |
| Total customers | 30,000 |
| Customers with next-month default label | 6,636 |
| Overall observed default rate | 22.12% |
| Random Forest test ROC-AUC | 0.7742 |
| Logistic Regression test ROC-AUC | 0.7544 |
| Random Forest test accuracy at 30% | 79.85% |
| Random Forest test precision at 30% | 54.43% |
| Random Forest test recall at 30% | 54.63% |

In the full portfolio, customers coded `PAY_0 = 2` had an observed default rate of 69.14%, compared with 12.81% for `PAY_0 = 0`. The low-credit-limit segment (<NT$50,000) had a 36.07% default rate; the high-credit-limit segment (at least NT$200,000) had a 15.13% rate. These are associations in historical data, not evidence that repayment status or credit limits cause an outcome.

The Random Forest identified 725 of the 1,327 actual defaults in the test sample. It also flagged 607 customers who did not default and missed 602 who did. Overall accuracy is less informative than those counts: a model that always predicted no default would already be 77.88% accurate on this test sample.

## Choosing a prediction threshold

I compared thresholds on the validation split before refitting the Random Forest. This table uses the 6,000-record validation set, not the final test set:

| Threshold | Flagged | Actual defaults found | False alarms | Missed defaults | Recall |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20% | 2,113 | 905 | 1,208 | 422 | 68.20% |
| 30% | 1,318 | 723 | 595 | 604 | 54.48% |
| 40% | 889 | 559 | 330 | 768 | 42.13% |
| 50% | 642 | 442 | 200 | 885 | 33.31% |

At 20%, the model catches more defaults but would send substantially more customers for follow-up. At 50%, it raises fewer false alarms but misses many more defaults. The 30% cutoff is a compromise for this demonstration, not an optimal banking policy.

The notebook also includes a simple sensitivity check using hypothetical relative costs: `cost = false alarms + (missed-default cost ratio × missed defaults)`. If a missed default were assigned twice the cost of a false alarm, 30% has the lowest illustrative cost among these four thresholds (1,803 units). At a five-to-one ratio, 20% would be preferred (3,318 units). These numbers are not money, estimated credit losses or real operating costs. An actual decision would require exposure, loss, review costs, customer impact and reliable calibration.

## What I used

| Tool | Work completed |
| --- | --- |
| Excel | Data checks, portfolio summary, PivotTables and repayment-risk comparisons |
| SQLite | Aggregations, repayment-status grouping and credit-limit segmentation using `CASE WHEN`, `GROUP BY` and subqueries |
| Python / scikit-learn | 80/20 stratified split, training/validation subset, model comparison, threshold analysis, permutation importance and calibration |
| Power BI | Portfolio overview and separate model-performance report page |

The reported modelling pipeline uses 19 predictors: 13 numeric features and six categorical repayment-status features. I excluded the ID and demographic fields from the model predictors. This does not establish fairness; proxy features and differential error rates would still need to be tested.

## Reproducing the analysis

The repository includes the Excel workbook, queries, modelling notebook, Power BI template and both dashboard screenshots.

1. Download the original `default of credit card clients.xls` dataset from [UCI](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients). Extract the `.xls` file from the download if needed.
2. Install Python packages: `python -m pip install -r python/requirements.txt`.
3. From the repository root, run:

   ```bash
   python data/prepare_data.py --input "default of credit card clients.xls" --output data/credit_risk_data.csv --sqlite-db data/credit_risk.db
   ```

   The script checks for 30,000 rows, 25 columns and 6,636 default labels, saves the cleaned CSV, and creates a `credit_clients` table in SQLite. If you already have the cleaned CSV, you can also pass it as `--input`.
4. Open `python/credit_risk_default_prediction.ipynb` in Jupyter or Google Colab and run the cells in order. For Colab, upload the prepared CSV when prompted. The notebook saves `credit_risk_test_predictions.csv` for the model dashboard.
5. Run the statements in `sql/credit_risk_analysis.sql` against `data/credit_risk.db`, one query at a time, using DB Browser for SQLite or another SQLite client.
6. Open `powerbi/credit_risk_dashboard.pbit` in Power BI Desktop and reconnect its two CSV sources to your local files. See [Power BI setup](powerbi/README.md).

All paths in the repository are relative to its root. The `.pbit` is a report template, not a self-contained `.pbix` report with data. Source paths from the original author's computer must be changed when opening it elsewhere.

## Repository files

| Path | Purpose |
| --- | --- |
| [`excel/credit_risk_analysis.xlsx`](excel/credit_risk_analysis.xlsx) | Excel analysis and PivotTables |
| [`sql/credit_risk_analysis.sql`](sql/credit_risk_analysis.sql) | Six exploratory SQL queries |
| [`python/credit_risk_default_prediction.ipynb`](python/credit_risk_default_prediction.ipynb) | Model training, evaluation and cost-sensitivity examples |
| [`python/requirements.txt`](python/requirements.txt) | Python dependencies |
| [`data/prepare_data.py`](data/prepare_data.py) | Convert the public UCI file and optionally build SQLite database |
| [`data/data_source.md`](data/data_source.md) | Data attribution and field preparation |
| [`powerbi/credit_risk_dashboard.pbit`](powerbi/credit_risk_dashboard.pbit) | Power BI report template |
| [`powerbi/screenshots/`](powerbi/screenshots/) | Screenshots of the finished pages |

## Limitations

The data comes from one historical Taiwanese sample, so there is no evidence that these results will generalise to current customers. There is no independent out-of-time test period. The test data was inspected during the original exploratory modelling process; despite organising the reproducible notebook around validation-first analysis, the final metrics should not be described as a fully untouched benchmark.

The model predicts a binary default label, not financial loss. It does not estimate exposure at default, loss given default or the cost of contacting customers. The cost scenarios above are hypothetical. Excluding demographic variables is not a fairness audit, and permutation importance indicates predictive reliance rather than causality.

## Source

Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository. [DOI: 10.24432/C55S3H](https://doi.org/10.24432/C55S3H). Data licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).