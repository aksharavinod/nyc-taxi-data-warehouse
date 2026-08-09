SELECT
    vendor_id,
    pickup_datetime,
    fare_amount,
    total_amount
FROM {{ ref('stg_taxi_trips') }}
WHERE total_amount < fare_amount