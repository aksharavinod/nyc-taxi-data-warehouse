FROM apache/airflow:2.10.2

USER root

RUN apt-get update && apt-get install -y git && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

USER airflow

RUN pip install --no-cache-dir \
    dbt-bigquery \
    google-cloud-bigquery \
    google-auth \
    great-expectations