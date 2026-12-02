-- Daily Mobile Money Fraud KPIs
SELECT
    DATE(transaction_timestamp) AS tx_date,
    tx_type,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN decision = 'BLOCK' THEN 1 ELSE 0 END) AS blocked_transactions,
    SUM(CASE WHEN is_fraud = 1 THEN amount ELSE 0 END) AS gross_fraud_volume
FROM {{ ref('stg_transactions') }}
GROUP BY 1, 2
