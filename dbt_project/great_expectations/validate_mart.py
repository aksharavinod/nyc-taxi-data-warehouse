import great_expectations as gx


context = gx.get_context()


data_source = context.data_sources.add_bigquery(
    name="bigquery_nyc_taxi_mart",
    connection_string="bigquery://nyc-taxi-dw-498208/mart",
)


data_asset = data_source.add_table_asset(
    name="daily_trip_summary",
    table_name="daily_trip_summary",
)


batch_definition = data_asset.add_batch_definition_whole_table(
    name="daily_trip_summary_all_rows",
)


batch = batch_definition.get_batch()


suite = gx.ExpectationSuite(
    name="daily_trip_summary_quality"
)


# 1. Mart must contain at least one daily record.
suite.add_expectation(
    gx.expectations.ExpectTableRowCountToBeBetween(
        min_value=1
    )
)


# 2. Trip date must not be NULL.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="trip_date"
    )
)


# 3. Each trip date must appear only once.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="trip_date"
    )
)


# 4. Total trips must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="total_trips",
        min_value=0,
        strict_min=True,
    )
)


# 5. Average fare must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="avg_fare_amount",
        min_value=0,
        strict_min=True,
    )
)


# 6. Total revenue must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="total_revenue",
        min_value=0,
        strict_min=True,
    )
)


# 7. Average trip distance must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="avg_trip_distance",
        min_value=0,
        strict_min=True,
    )
)


# 8. Average trip duration must be greater than zero.
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="avg_trip_duration_minutes",
        min_value=0,
        strict_min=True,
    )
)


context.suites.add_or_update(suite)


validation_result = batch.validate(suite)


print(validation_result)