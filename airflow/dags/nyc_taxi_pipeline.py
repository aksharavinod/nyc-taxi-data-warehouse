from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "akshara",
}

with DAG(
    dag_id="nyc_taxi_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    default_args=default_args,
    tags=["nyc", "dbt", "great_expectations"],
) as dag:

    ingest_raw = BashOperator(
        task_id="ingest_raw",
        bash_command="""
        cd /opt/airflow/project &&
        python ingestion/load_raw.py
        """
    )

    validate_raw = BashOperator(
        task_id="validate_raw",
        bash_command="""
        cd /opt/airflow/project/dbt_project &&
        python great_expectations/validate_raw.py
        """
    )

    dbt_staging = BashOperator(
        task_id="dbt_staging",
        bash_command="""
        cd /opt/airflow/project/dbt_project &&
        dbt run --profiles-dir .dbt --select staging
        """
    )

    validate_intermediate = BashOperator(
        task_id="validate_intermediate",
        bash_command="""
        cd /opt/airflow/project/dbt_project &&
        python great_expectations/validate_intermediate.py
        """
    )

    dbt_mart = BashOperator(
        task_id="dbt_mart",
        bash_command="""
        cd /opt/airflow/project/dbt_project &&
        dbt run --profiles-dir .dbt --select mart
        """
    )

    validate_mart = BashOperator(
        task_id="validate_mart",
        bash_command="""
        cd /opt/airflow/project/dbt_project &&
        python great_expectations/validate_mart.py
        """
    )

    (
        ingest_raw
        >> validate_raw
        >> dbt_staging
        >> validate_intermediate
        >> dbt_mart
        >> validate_mart
    )