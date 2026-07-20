-- 03. Calculate the overall next-month default rate

SELECT
    COUNT(*) AS total_customers,
    SUM(default_next_month) AS default_customers,
    COUNT(*) - SUM(default_next_month) AS non_default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM raw.credit_card_clients;
