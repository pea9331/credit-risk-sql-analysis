-- 05. Compare customers with and without recent positive delinquency

SELECT
    CASE
        WHEN repayment_status_sep > 0
          OR repayment_status_aug > 0
          OR repayment_status_jul > 0
        THEN 'recent_positive_delinquency'
        ELSE 'no_recent_positive_delinquency'
    END AS recent_delinquency_group,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM raw.credit_card_clients
GROUP BY 1
ORDER BY 1;
