-- 09. Combine recent delinquency and high utilization into four risk groups

WITH customer_utilization AS (
    SELECT
        customer_id,
        default_next_month,
        1.0 * bill_amount_sep / credit_limit AS credit_utilization_sep
    FROM raw.credit_card_clients
),

customer_delinquency AS (
    SELECT
        customer_id,
        CASE WHEN repayment_status_sep > 0 THEN 1 ELSE 0 END
        + CASE WHEN repayment_status_aug > 0 THEN 1 ELSE 0 END
        + CASE WHEN repayment_status_jul > 0 THEN 1 ELSE 0 END
            AS positive_delinquency_months
    FROM raw.credit_card_clients
),

risk_signal_group AS (
    SELECT
        cu.customer_id,
        cu.default_next_month,
        CASE
            WHEN cu.credit_utilization_sep > 0.6
             AND cd.positive_delinquency_months > 0
                THEN 4
            WHEN cu.credit_utilization_sep <= 0.6
             AND cd.positive_delinquency_months > 0
                THEN 3
            WHEN cu.credit_utilization_sep > 0.6
             AND cd.positive_delinquency_months = 0
                THEN 2
            ELSE 1
        END AS risk_group_order,
        CASE
            WHEN cu.credit_utilization_sep > 0.6
             AND cd.positive_delinquency_months > 0
                THEN 'both_signals'
            WHEN cu.credit_utilization_sep <= 0.6
             AND cd.positive_delinquency_months > 0
                THEN 'recent_delinquency_only'
            WHEN cu.credit_utilization_sep > 0.6
             AND cd.positive_delinquency_months = 0
                THEN 'high_utilization_only'
            ELSE 'neither_signal'
        END AS risk_signal
    FROM customer_utilization AS cu
    JOIN customer_delinquency AS cd
        ON cu.customer_id = cd.customer_id
)

SELECT
    risk_signal,
    COUNT(*) AS customer_count,
    SUM(default_next_month) AS default_customers,
    ROUND(
        100.0 * SUM(default_next_month) / COUNT(*),
        2
    ) AS default_rate_pct
FROM risk_signal_group
GROUP BY risk_group_order, risk_signal
ORDER BY risk_group_order;
