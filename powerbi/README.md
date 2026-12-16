# Power BI report setup

This folder contains a Power BI Desktop report template and two screenshots from the finished project.

- `credit_risk_dashboard.pbit`: the report template. It includes two report pages, visual layouts, queries, calculated columns and DAX measures, but does not embed the imported data.
- `screenshots/portfolio_overview.png`: the full-portfolio risk breakdown.
- `screenshots/model_performance.png`: the held-out-sample Random Forest results.

## Reconnect the data sources

The template was made using CSVs stored at fixed paths on the original Windows computer. Those paths will not exist on another machine. The template therefore needs its sources reconnected before its visuals can populate.

1. Prepare `data/credit_risk_data.csv` using `data/prepare_data.py`, as explained in the main README.
2. Run the Python notebook; it creates `credit_risk_test_predictions.csv` with 6,000 test records and model predictions.
3. Open `credit_risk_dashboard.pbit` in Power BI Desktop.
4. Select **Transform data** and inspect the two Power Query sources. Edit the path used by `File.Contents(...)` in each query:
   - `Portfolio` → `credit_risk_data.csv` (30,000 records; 25 columns).
   - `Model Test` → `credit_risk_test_predictions.csv` (6,000 records; 28 columns).
5. Select **Close & Apply**, refresh the report, and check the totals below.
6. For a locally saved report with the imported data, select **File → Save As** and save the file as a `.pbix` in Power BI Desktop. The GitHub repository currently distributes the `.pbit` template only.

## Checks after refreshing

| Measure | Expected value |
| --- | ---: |
| Portfolio customers | 30,000 |
| Portfolio defaults | 6,636 |
| Portfolio default rate | 22.12% |
| Model test customers | 6,000 |
| Test actual defaults | 1,327 |
| Test accounts flagged at 30% | 1,332 |
| Test true positives | 725 |
| Test false positives | 607 |
| Test false negatives | 602 |

The page with portfolio analysis should initially have the Credit Limit Group slicer set to **All**. If another limit segment is selected, the KPIs and repayment-status chart can change. The Key Insights text currently describes full-portfolio results, not the selected segment.

The `Model Test` table includes DAX measures and calculated columns. Keep its table and field names unchanged when reconnecting the CSV source. The screenshots show the finished layouts without requiring Power BI Desktop.

The original `.pbit` is provided unchanged; I did not attempt an unsupported binary conversion into a `.pbix`. A working `.pbix` needs to be created and verified in Power BI Desktop.
