SELECT
    vendor_id,
    pickup_datetime,
    dropoff_datetime
FROM {{ ref('stg_taxi_trips') }}
WHERE dropoff_datetime < pickup_datetime