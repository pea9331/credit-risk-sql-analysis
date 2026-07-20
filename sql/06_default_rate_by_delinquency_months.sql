-- 06. Compare default rates by the number of recent delinquency months

WITH customer_delinquency AS (
    SELECT
        default_next_month,
        CASE WHEN repayment_status_sep > 0 THEN 1 ELSE 0 END
        + CASE WHEN repayment_status_aug > 0 THEN 1 ELSE 0 END
        + CASE WHEN repayment_status_jul > 0 THEN 1 ELSE 0 END
            AS positive_delinquency_months
    FROM raw.credit_card_clients
)

SELECT
    positive_delinquency_months,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM customer_delinquency
GROUP BY positive_delinquency_months
ORDER BY positive_delinquency_months;
