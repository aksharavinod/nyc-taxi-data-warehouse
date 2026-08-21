# NYC Taxi Data Warehouse

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-2.10-red?logo=apacheairflow)
![dbt](https://img.shields.io/badge/dbt-Core-orange?logo=dbt)
![Google BigQuery](https://img.shields.io/badge/Google%20BigQuery-Data%20Warehouse-blue?logo=googlebigquery)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker)
![Great Expectations](https://img.shields.io/badge/Great%20Expectations-Data%20Quality-green)

An end-to-end cloud data engineering pipeline that ingests NYC Taxi trip data into Google BigQuery, transforms it using dbt, validates data quality with Great Expectations, and orchestrates the complete workflow using Apache Airflow running in Docker.

---
## Skills Demonstrated

- Python ETL Development
- SQL Data Modeling
- Data Warehouse Design
- BigQuery
- dbt Transformations
- Data Quality Validation
- Apache Airflow
- Docker
- Cloud Data Engineering

---

## Project Highlights

- End-to-end ELT pipeline using modern data engineering tools
- Containerized development environment with Docker
- Automated workflow orchestration using Apache Airflow
- Cloud-native data warehouse built on Google BigQuery
- Modular SQL transformations with dbt
- Data quality validation using Great Expectations
- Multi-layer warehouse architecture (Raw → Staging → Intermediate → Mart)
  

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

```mermaid
flowchart LR

A[NYC Taxi Dataset]
B[Python Ingestion]
C[(BigQuery Raw)]
D[(dbt Staging)]
E[(dbt Intermediate)]
F[(dbt Mart)]
G[Great Expectations]
H[Apache Airflow]

A --> B
B --> C
C --> D
D --> E
E --> F

C -. Validate .-> G
D -. Validate .-> G
E -. Validate .-> G
F -. Validate .-> G

H --> B
H --> G
H --> D
H --> E
H --> F
```
---

## Technology Stack

| Category | Technology |
|-----------|------------|
| Programming | Python |
| Cloud Platform | Google Cloud Platform |
| Data Warehouse | BigQuery |
| Data Transformation | dbt Core |
| Data Quality | Great Expectations |
| Workflow Orchestration | Apache Airflow |
| Containerization | Docker & Docker Compose |
| Database Language | SQL |
| Version Control | Git & GitHub |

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

1. Extract NYC Taxi trip records.
2. Load raw data into BigQuery.
3. Validate the Raw layer.
4. Transform data into the Staging layer using dbt.
5. Validate the Staging layer.
6. Build Intermediate models.
7. Validate the Intermediate layer.
8. Build Mart models.
9. Validate the Mart layer.
10. Complete the Airflow DAG.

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

---

### Pipeline Execution

![Pipeline Execution](screenshots/Gantt.jpg)

---

### Raw Layer

![Raw Layer](screenshots/raw_taxi_trips.jpg)

---

### Staging Layer

![Staging Layer](screenshots/staging_taxi_trips.jpg)

---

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
## Challenges Solved

During development, several real-world engineering challenges were addressed:

- Configured Google BigQuery authentication inside Docker containers using Application Default Credentials.
- Built a fully Dockerized Apache Airflow environment.
- Integrated Great Expectations with BigQuery for automated validation.
- Orchestrated dbt transformations through Apache Airflow.
- Implemented a multi-layer data warehouse architecture.
- Managed project dependencies across Docker, Python, dbt, and Airflow.

---

## Future Enhancements

- Incremental dbt models
- CI/CD using GitHub Actions
- Data lineage visualization
- Looker Studio dashboard
- Automated monitoring and alerting
- Unit testing for transformations
