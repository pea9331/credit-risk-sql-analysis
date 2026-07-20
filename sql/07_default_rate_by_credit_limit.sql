-- 07. Compare default rates across credit-limit bands

WITH customer_credit_group AS (
    SELECT
        default_next_month,
        CASE
            WHEN credit_limit <= 100000 THEN 1
            WHEN credit_limit <= 200000 THEN 2
            WHEN credit_limit <= 300000 THEN 3
            WHEN credit_limit <= 500000 THEN 4
            ELSE 5
        END AS credit_limit_group_order,
        CASE
            WHEN credit_limit <= 100000 THEN 'le_100k'
            WHEN credit_limit <= 200000 THEN '100k_to_200k'
            WHEN credit_limit <= 300000 THEN '200k_to_300k'
            WHEN credit_limit <= 500000 THEN '300k_to_500k'
            ELSE 'gt_500k'
        END AS credit_limit_group
    FROM raw.credit_card_clients
)

SELECT
    credit_limit_group,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM customer_credit_group
GROUP BY credit_limit_group_order, credit_limit_group
ORDER BY credit_limit_group_order;
