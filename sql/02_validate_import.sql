-- 02. Validate the imported source data

SELECT
    COUNT(*) AS row_count,
    COUNT(DISTINCT customer_id) AS distinct_customer_count,
    MIN(customer_id) AS min_customer_id,
    MAX(customer_id) AS max_customer_id,
    SUM(default_next_month) AS default_customers
FROM raw.credit_card_clients;

SELECT
    default_next_month,
    COUNT(*) AS customer_count
FROM raw.credit_card_clients
GROUP BY default_next_month
ORDER BY default_next_month;

SELECT
    SUM(customer_id) AS customer_id_sum,
    SUM(credit_limit) AS credit_limit_sum,
    SUM(bill_amount_sep) AS bill_amount_sep_sum,
    SUM(payment_amount_sep) AS payment_amount_sep_sum
FROM raw.credit_card_clients;
