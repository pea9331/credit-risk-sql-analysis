-- 08. Compare default rates across September credit-utilization bands

WITH customer_utilization AS (
    SELECT
        default_next_month,
        1.0 * bill_amount_sep / credit_limit AS credit_utilization_sep
    FROM raw.credit_card_clients
),

utilization_group AS (
    SELECT
        default_next_month,
        CASE
            WHEN credit_utilization_sep <= 0 THEN 1
            WHEN credit_utilization_sep <= 0.3 THEN 2
            WHEN credit_utilization_sep <= 0.6 THEN 3
            WHEN credit_utilization_sep <= 0.9 THEN 4
            ELSE 5
        END AS utilization_group_order,
        CASE
            WHEN credit_utilization_sep <= 0
                THEN 'non_positive_bill'
            WHEN credit_utilization_sep <= 0.3
                THEN 'low_utilization'
            WHEN credit_utilization_sep <= 0.6
                THEN 'medium_utilization'
            WHEN credit_utilization_sep <= 0.9
                THEN 'high_utilization'
            ELSE 'very_high_utilization'
        END AS credit_utilization_group
    FROM customer_utilization
)

SELECT
    credit_utilization_group,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM utilization_group
GROUP BY utilization_group_order, credit_utilization_group
ORDER BY utilization_group_order;
