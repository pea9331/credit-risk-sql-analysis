-- 04. Compare default rates by September repayment-status code

SELECT
    repayment_status_sep,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM raw.credit_card_clients
GROUP BY repayment_status_sep
ORDER BY repayment_status_sep;
