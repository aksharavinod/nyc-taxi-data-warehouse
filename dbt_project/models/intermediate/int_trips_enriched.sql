SELECT
    vendor_id,

    pickup_datetime,
    dropoff_datetime,

    trip_date,

    passenger_count,

    trip_distance,

    fare_amount,

    total_amount,

    trip_duration_minutes,

    SAFE_DIVIDE(fare_amount, trip_distance) AS fare_per_mile,

    EXTRACT(HOUR FROM pickup_datetime) AS pickup_hour,

    IF(
        EXTRACT(DAYOFWEEK FROM pickup_datetime) IN (1, 7),
        TRUE,
        FALSE
    ) AS is_weekend

FROM {{ ref('stg_taxi_trips') }}