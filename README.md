# NYC Taxi Data Warehouse Migration

A modern data engineering project demonstrating:

- Python ingestion
- Google BigQuery
- dbt transformations
- Data quality validation
- Cloud data warehouse architecture

## Architecture

Source Dataset
→ Python Ingestion
→ BigQuery Raw Layer
→ dbt Staging Layer
→ dbt Intermediate Layer
→ dbt Mart Layer
→ Data Quality Checks