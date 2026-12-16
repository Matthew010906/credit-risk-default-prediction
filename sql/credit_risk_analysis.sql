-- Credit Risk Analytics | Exploratory SQL Analysis
-- Database: credit_risk.db | Table: credit_clients
-- Reconstructed from the project's completed SQL analysis.
-- Dataset: historical Taiwanese credit card clients (2005); values in NT$.
-- Read-only SELECT queries. Run individually in DB Browser for SQLite.

-- 1. Portfolio overview
SELECT
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    COUNT(*) - SUM(DEFAULT_NEXT_MONTH) AS total_non_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct
FROM credit_clients;

-- 2. Default rate by latest repayment status
SELECT
    PAY_0,
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct
FROM credit_clients
GROUP BY PAY_0
ORDER BY PAY_0 ASC;

-- 3. Focus on accounts with a positive repayment-delay code
SELECT
    PAY_0,
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct
FROM credit_clients
WHERE PAY_0 >= 1
GROUP BY PAY_0
ORDER BY PAY_0 ASC;

-- 4. Repayment-behaviour segments
SELECT
    CASE
        WHEN PAY_0 >= 2 THEN '2+ Months Delayed'
        WHEN PAY_0 = 1 THEN '1 Month Delayed'
        ELSE 'No Positive Delay Code'
    END AS repayment_group,
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct
FROM credit_clients
GROUP BY repayment_group
ORDER BY default_rate_pct DESC;

-- 5. Credit-limit segments: thresholds are analytical choices, not policy rules
SELECT
    CASE
        WHEN LIMIT_BAL < 50000 THEN 'Low Limit'
        WHEN LIMIT_BAL < 200000 THEN 'Medium Limit'
        ELSE 'High Limit'
    END AS credit_limit_group,
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct
FROM credit_clients
GROUP BY credit_limit_group
ORDER BY default_rate_pct DESC;

-- 6. Two-variable segmentation, including share of all defaults
SELECT
    CASE
        WHEN LIMIT_BAL < 50000 THEN 'Low Limit'
        WHEN LIMIT_BAL < 200000 THEN 'Medium Limit'
        ELSE 'High Limit'
    END AS credit_limit_group,
    CASE
        WHEN PAY_0 >= 2 THEN '2+ Months Delayed'
        WHEN PAY_0 = 1 THEN '1 Month Delayed'
        ELSE 'No Positive Delay Code'
    END AS repayment_group,
    COUNT(*) AS total_customers,
    SUM(DEFAULT_NEXT_MONTH) AS total_defaults,
    ROUND(100.0 * AVG(DEFAULT_NEXT_MONTH), 2) AS default_rate_pct,
    ROUND(
        100.0 * SUM(DEFAULT_NEXT_MONTH)
        / (SELECT SUM(DEFAULT_NEXT_MONTH) FROM credit_clients), 2
    ) AS share_of_all_defaults_pct
FROM credit_clients
GROUP BY credit_limit_group, repayment_group
ORDER BY share_of_all_defaults_pct DESC;
