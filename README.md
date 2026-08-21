# NYC Taxi Data Warehouse

An end-to-end cloud data engineering pipeline that ingests NYC Taxi Trip data into Google BigQuery, transforms it using dbt, validates data quality with Great Expectations, and orchestrates the entire workflow using Apache Airflow running on Docker.

---

## Project Overview

This project demonstrates a modern ELT (Extract, Load, Transform) architecture built using industry-standard data engineering tools.

The pipeline performs the following:

1. Ingests raw NYC Taxi trip data into BigQuery.
2. Stores the dataset in the Raw layer.
3. Cleans and transforms the data using dbt.
4. Builds Staging, Intermediate, and Mart models.
5. Validates data quality using Great Expectations.
6. Orchestrates the complete workflow with Apache Airflow.

---

## Architecture

```
                  NYC Taxi Dataset
                         │
                         ▼
                Python Data Ingestion
                         │
                         ▼
              Google BigQuery (Raw)
                         │
                         ▼
                dbt Staging Models
                         │
                         ▼
             dbt Intermediate Models
                         │
                         ▼
                 dbt Mart Models
                         │
                         ▼
          Great Expectations Validation
                         │
                         ▼
              Apache Airflow Orchestration
```

---

## Technology Stack

| Component | Technology |
|----------|------------|
| Programming | Python |
| Data Warehouse | Google BigQuery |
| Data Transformation | dbt |
| Data Validation | Great Expectations |
| Workflow Orchestration | Apache Airflow |
| Containerization | Docker & Docker Compose |
| Database Language | SQL |

---

## Project Structure

```
nyc-taxi-dw/
│
├── airflow/
├── dbt_project/
├── ingestion/
├── credentials/
├── screenshots/
├── README.md
└── requirements.txt
```

---

## Pipeline Workflow

1. Load raw NYC Taxi data into BigQuery.
2. Validate raw data.
3. Execute dbt staging models.
4. Validate staging layer.
5. Execute dbt intermediate models.
6. Validate intermediate layer.
7. Execute dbt mart models.
8. Validate mart layer.

---

## Data Quality Checks

Great Expectations validates the data at multiple stages:

- Raw Layer
  - Row count validation
  - Null checks
  - Schema validation

- Staging Layer
  - Column existence
  - Data type validation
  - Missing value checks

- Intermediate Layer
  - Business rule validation
  - Derived column validation

- Mart Layer
  - Aggregate validation
  - Metric consistency

---

## Sample Results

| Layer | Records |
|--------|---------:|
| Raw | 100,000 |
| Staging | 98,303 |
| Mart | 1 daily summary |

Example mart output:

| Trip Date | Total Trips | Revenue |
|-----------|------------:|---------:|
| 2018-01-01 | 98,303 | 1,628,800.34 |

---

## Screenshots

### Airflow DAG

![Airflow DAG](screenshots/graph.jpg)

### Pipeline Execution

![Pipeline Execution](screenshots/Gantt.jpg)

### Raw Layer

![Raw Layer](screenshots/raw_taxi_trips.jpg)

### Staging Layer

![Staging Layer](screenshots/staging_taxi_trips.jpg)

### Mart Layer

![Mart Layer](screenshots/mart_daily_trip_summary.jpg)

---

## Setup

Clone the repository

```bash
git clone https://github.com/aksharavinod/nyc-taxi-data-warehouse.git
cd nyc-taxi-data-warehouse
```

Start Airflow

```bash
cd airflow
docker compose up --build
```

Run the Airflow DAG from the web UI.

---

## Key Features

- End-to-end ELT pipeline
- Dockerized environment
- Automated workflow orchestration
- Cloud-native data warehouse
- Data quality validation
- Modular dbt transformations
- Reproducible project structure

---

## Future Improvements

- Incremental dbt models
- CI/CD using GitHub Actions
- Data lineage visualization
- Looker Studio dashboard
- Automated testing and deployment
