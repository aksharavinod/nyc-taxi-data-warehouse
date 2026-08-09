SELECT
    vendor_id,
    pickup_datetime,
    dropoff_datetime,
    trip_duration_minutes
FROM {{ ref('stg_taxi_trips') }}
WHERE trip_duration_minutes < 0