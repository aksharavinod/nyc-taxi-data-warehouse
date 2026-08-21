SELECT
    trip_date,

    COUNT(*) AS total_trips,

    AVG(fare_amount) AS avg_fare_amount,

    SUM(total_amount) AS total_revenue,

    AVG(trip_distance) AS avg_trip_distance,

    AVG(trip_duration_minutes) AS avg_trip_duration_minutes

FROM {{ ref('int_trips_enriched') }}

GROUP BY trip_date
ORDER BY trip_date