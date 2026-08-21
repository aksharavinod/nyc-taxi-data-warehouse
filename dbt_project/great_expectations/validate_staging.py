import great_expectations as gx


context = gx.get_context()


data_source = context.data_sources.add_bigquery(
    name="bigquery_nyc_taxi_staging",
    connection_string="bigquery://nyc-taxi-dw-498208/staging",
)


data_asset = data_source.add_table_asset(
    name="stg_taxi_trips",
    table_name="stg_taxi_trips",
)


batch_definition = data_asset.add_batch_definition_whole_table(
    name="stg_taxi_trips_all_rows",
)


batch = batch_definition.get_batch()


suite = gx.ExpectationSuite(
    name="stg_taxi_trips_quality"
)


suite.add_expectation(
    gx.expectations.ExpectTableRowCountToBeBetween(
    min_value=98000
)
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="vendor_id"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="pickup_datetime"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="dropoff_datetime"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="trip_date"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="trip_distance"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="fare_amount"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="total_amount"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="trip_duration_minutes"
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="fare_amount",
        min_value=0,
        strict_min=True,
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="trip_distance",
        min_value=0,
        strict_min=True,
    )
)


suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="trip_duration_minutes",
        min_value=0,
        strict_min=True,
    )
)


context.suites.add_or_update(suite)


validation_result = batch.validate(suite)


print(validation_result)