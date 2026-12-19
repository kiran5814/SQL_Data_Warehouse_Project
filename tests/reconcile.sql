-- Read-only checks. Both differences should be zero.
WITH source_totals AS (
    SELECT COUNT_BIG(*) AS lines, SUM(CAST(sls_sales AS bigint)) AS sales FROM silver.crm_sales_details
), model_totals AS (
    SELECT COUNT_BIG(*) AS lines, SUM(CAST(sales_amount AS bigint)) AS sales FROM gold.fact_sales
)
SELECT m.lines - s.lines AS line_difference, m.sales - s.sales AS sales_difference
FROM source_totals s CROSS JOIN model_totals m;
