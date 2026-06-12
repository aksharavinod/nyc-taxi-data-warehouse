from google.cloud import bigquery
from google.oauth2 import service_account

PROJECT_ID = "nyc-taxi-dw-498208"

KEY_PATH = r"E:\Projects\nyc-taxi-dw\credentials\nyc-taxi-dw-498208-8c0419e0c8d7.json"

credentials = service_account.Credentials.from_service_account_file(
    KEY_PATH
)

client = bigquery.Client(
    credentials=credentials,
    project=PROJECT_ID
)

query = """
CREATE OR REPLACE TABLE `nyc-taxi-dw-498208.raw.taxi_trips` AS
SELECT
    vendor_id,
    pickup_datetime,
    dropoff_datetime,
    passenger_count,
    trip_distance,
    fare_amount,
    total_amount
FROM `bigquery-public-data.new_york_taxi_trips.tlc_yellow_trips_2018`
LIMIT 100000
"""

job = client.query(query)

job.result()

print("raw.taxi_trips created successfully")