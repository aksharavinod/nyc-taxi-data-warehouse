import great_expectations as gx


context = gx.get_context()


data_source = context.data_sources.add_bigquery(
    name="bigquery_nyc_taxi_intermediate",
    connection_string="bigquery://nyc-taxi-dw-498208/staging",
)


data_asset = data_source.add_table_asset(
    name="int_trips_enriched",
    table_name="int_trips_enriched",
)


batch_definition = data_asset.add_batch_definition_whole_table(
    name="int_trips_enriched_all_rows",
)


batch = batch_definition.get_batch()


suite = gx.ExpectationSuite(
    name="int_trips_enriched_quality"
)


# 1. Row count should match the staging layer approximately.
suite.add_expectation(
    gx.expectations.ExpectTableRowCountToBeBetween(
        min_value=98000
    )
)


# 2. Required columns must not contain NULL values.
for column in [
    "vendor_id",
    "pickup_datetime",
    "dropoff_datetime",
    "trip_date",
    "trip_distance",
    "fare_amount",
    "total_amount",
    "trip_duration_minutes",
    "fare_per_mile",
    "pickup_hour",
    "is_weekend",
]:
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToNotBeNull(
            column=column
        )
    )


# 3. Trip distance must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="trip_distance",
        min_value=0,
        strict_min=True,
    )
)


# 4. Fare amount must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="fare_amount",
        min_value=0,
        strict_min=True,
    )
)


# 5. Trip duration must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="trip_duration_minutes",
        min_value=0,
        strict_min=True,
    )
)


# 6. Fare per mile must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="fare_per_mile",
        min_value=0,
        strict_min=True,
    )
)


# 7. Pickup hour must be between 0 and 23.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="pickup_hour",
        min_value=0,
        max_value=23,
        strict_min=False,
        strict_max=False,
    )
)


context.suites.add_or_update(suite)


validation_result = batch.validate(suite)


print(validation_result)