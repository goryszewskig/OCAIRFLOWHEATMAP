from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

DEFAULT_ARGS = {
    "owner": "smart-scheduler-demo",
    "depends_on_past": False,
    "retries": 0,
}


def build_dag(dag_id, schedule, tags):
    dag = DAG(
        dag_id=dag_id,
        default_args=DEFAULT_ARGS,
        description="Synthetic DAG generated for schedule heatmap testing",
        start_date=datetime(2024, 1, 1),
        schedule=schedule,
        catchup=False,
        tags=tags,
    )

    start = EmptyOperator(task_id="start", dag=dag)
    validate = EmptyOperator(task_id="validate", dag=dag)
    transform = EmptyOperator(task_id="transform", dag=dag)
    publish = EmptyOperator(task_id="publish", dag=dag)
    end = EmptyOperator(task_id="end", dag=dag)

    start >> validate >> transform >> publish >> end
    return dag

demo_weekly_011 = build_dag('demo_weekly_011', '50 1 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_012 = build_dag('demo_weekly_012', '1 3 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_013 = build_dag('demo_weekly_013', '12 5 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_014 = build_dag('demo_weekly_014', '23 7 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_015 = build_dag('demo_weekly_015', '34 9 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_016 = build_dag('demo_weekly_016', '45 11 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_017 = build_dag('demo_weekly_017', '56 13 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_018 = build_dag('demo_weekly_018', '7 15 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_019 = build_dag('demo_weekly_019', '18 17 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_020 = build_dag('demo_weekly_020', '29 19 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_021 = build_dag('demo_weekly_021', '40 21 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_022 = build_dag('demo_weekly_022', '51 23 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_023 = build_dag('demo_weekly_023', '2 1 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_024 = build_dag('demo_weekly_024', '13 3 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_025 = build_dag('demo_weekly_025', '24 5 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_026 = build_dag('demo_weekly_026', '35 7 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_027 = build_dag('demo_weekly_027', '46 9 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_028 = build_dag('demo_weekly_028', '57 11 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_029 = build_dag('demo_weekly_029', '8 13 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_030 = build_dag('demo_weekly_030', '19 15 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_031 = build_dag('demo_weekly_031', '30 17 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_032 = build_dag('demo_weekly_032', '41 19 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_033 = build_dag('demo_weekly_033', '52 21 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_034 = build_dag('demo_weekly_034', '3 23 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_035 = build_dag('demo_weekly_035', '14 1 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_036 = build_dag('demo_weekly_036', '25 3 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_037 = build_dag('demo_weekly_037', '36 5 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_038 = build_dag('demo_weekly_038', '47 7 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_039 = build_dag('demo_weekly_039', '58 9 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_040 = build_dag('demo_weekly_040', '9 11 * * THU', ['demo', 'weekly', 'thu'])
