-- 01. Create the raw schema and source table

CREATE SCHEMA IF NOT EXISTS raw;

CREATE TABLE raw.credit_card_clients (
    customer_id INTEGER PRIMARY KEY,
    credit_limit INTEGER NOT NULL,

    sex_code SMALLINT NOT NULL,
    education_code SMALLINT NOT NULL,
    marriage_code SMALLINT NOT NULL,
    age SMALLINT NOT NULL,

    repayment_status_sep SMALLINT NOT NULL,
    repayment_status_aug SMALLINT NOT NULL,
    repayment_status_jul SMALLINT NOT NULL,
    repayment_status_jun SMALLINT NOT NULL,
    repayment_status_may SMALLINT NOT NULL,
    repayment_status_apr SMALLINT NOT NULL,

    bill_amount_sep INTEGER NOT NULL,
    bill_amount_aug INTEGER NOT NULL,
    bill_amount_jul INTEGER NOT NULL,
    bill_amount_jun INTEGER NOT NULL,
    bill_amount_may INTEGER NOT NULL,
    bill_amount_apr INTEGER NOT NULL,

    payment_amount_sep INTEGER NOT NULL,
    payment_amount_aug INTEGER NOT NULL,
    payment_amount_jul INTEGER NOT NULL,
    payment_amount_jun INTEGER NOT NULL,
    payment_amount_may INTEGER NOT NULL,
    payment_amount_apr INTEGER NOT NULL,

    default_next_month SMALLINT NOT NULL
        CHECK (default_next_month IN (0, 1))
);
