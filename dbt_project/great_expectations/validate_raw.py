import great_expectations as gx

context = gx.get_context()

data_source = context.data_sources.add_bigquery(
    name="bigquery_nyc_taxi",
    connection_string="bigquery://nyc-taxi-dw-498208/raw",
)

data_asset = data_source.add_table_asset(
    name="raw_taxi_trips",
    table_name="taxi_trips",
)

batch_definition = data_asset.add_batch_definition_whole_table(
    name="raw_taxi_trips_all_rows",
)

batch = batch_definition.get_batch()

suite = gx.ExpectationSuite(
    name="raw_taxi_trips_quality"
)

# 1. Minimum row count
suite.add_expectation(
    gx.expectations.ExpectTableRowCountToBeBetween(
        min_value=100000
    )
)

# 2. Vendor ID must not be null
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="vendor_id"
    )
)

# 3. Pickup datetime must not be null
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="pickup_datetime"
    )
)

# 4. Dropoff datetime must not be null
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="dropoff_datetime"
    )
)

# 5. Trip distance must be greater than 0
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="trip_distance",
        min_value=0,
        strict_min=True
    )
)

# 6. Fare amount must be at least 0
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="fare_amount",
        min_value=0
    )
)

context.suites.add_or_update(suite)

validation_result = batch.validate(suite)

print(validation_result)