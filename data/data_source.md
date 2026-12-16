# Data source and preparation

## Original dataset

Default of Credit Card Clients, contributed by I-Cheng Yeh, from the UCI Machine Learning Repository.

- Dataset page: https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
- DOI: https://doi.org/10.24432/C55S3H
- Citation: Yeh, I. (2009). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository.
- License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse with attribution.
- Records: 30,000 Taiwanese credit-card clients; variables cover credit limits, repayment history, monthly bill amounts, and payment amounts in 2005.
- Prediction target: next-month default indicator (`0` = no default; `1` = default in the dataset).

## Preparing the CSV used in this project

1. Download `default of credit card clients.xls` from the dataset page.
2. Open the worksheet in Excel. The original workbook contains generic variable codes (`X1` through `X23`, `Y`) and descriptive field names on a separate row.
3. Retain the descriptive field names as column headers, ensure the identifier column is `ID`, and rename the target field to `DEFAULT_NEXT_MONTH`.
4. Confirm that there are 30,000 customer records and 25 columns (ID, 23 original predictors, and one target).
5. Save a working CSV as `credit_risk_data.csv` using CSV UTF-8. Keep the original download unchanged.
6. For SQLite, import the CSV as table `credit_clients`.

Expected checks: 30,000 total records; 6,636 with target = 1; 23,364 with target = 0 (22.12% default rate).

## Storage and reproducibility

The full dataset and SQLite `.db` file do not have to be committed to GitHub for the repository to explain the analysis. The download source and steps above allow readers to obtain the data from the original provider. The Python notebook prompts for the prepared CSV on upload; the supplied Power BI `.pbit` is a report template and may need to be reconnected to local CSV files. Do not upload any private customer data or unrelated personal files.

The project's credit-limit bands (<50,000; 50,000–<200,000; >=200,000 NT$) and repayment-delay groupings are exploratory choices, not financial-institution policy definitions. The negative and zero repayment status codes have differing conventions across secondary resources; consult the original data documentation and avoid interpreting them as uniformly spaced months overdue.
