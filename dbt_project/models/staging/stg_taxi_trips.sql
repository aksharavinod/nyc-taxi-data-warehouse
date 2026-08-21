{{ config(
    materialized='incremental'
) }}

SELECT
    vendor_id,

    pickup_datetime,
    dropoff_datetime,

    DATE(pickup_datetime) AS trip_date,

    passenger_count,

    trip_distance,

    fare_amount,

    total_amount,

    TIMESTAMP_DIFF(
        dropoff_datetime,
        pickup_datetime,
        MINUTE
    ) AS trip_duration_minutes

FROM `nyc-taxi-dw-498208.raw.taxi_trips`

WHERE fare_amount > 0
  AND trip_distance > 0
  AND pickup_datetime IS NOT NULL
  AND dropoff_datetime IS NOT NULL

  AND TIMESTAMP_DIFF(
        dropoff_datetime,
        pickup_datetime,
        MINUTE
      ) > 0

{% if is_incremental() %}

AND pickup_datetime > (
    SELECT MAX(pickup_datetime)
    FROM {{ this }}
)

{% endif %}