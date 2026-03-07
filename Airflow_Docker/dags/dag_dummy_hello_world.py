from datetime import datetime, timedelta

from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.standard.operators.python import PythonOperator


def hello_world(**context):
    """Print hello world message with execution date."""
    print("✅ Hello from the dummy Airflow DAG!")
    print(f"Execution date: {context['ds']}")


default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="dag_dummy_hello_world",
    description="A simple dummy DAG for testing Airflow",
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["dummy", "example"],
) as dag:

    start = EmptyOperator(task_id="start")

    hello = PythonOperator(
        task_id="hello_world",
        python_callable=hello_world,
    )

    end = EmptyOperator(task_id="end")

    start >> hello >> end
