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

demo_daily_001 = build_dag('demo_daily_001', '0 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_002 = build_dag('demo_daily_002', '7 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_003 = build_dag('demo_daily_003', '14 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_004 = build_dag('demo_daily_004', '21 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_005 = build_dag('demo_daily_005', '28 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_006 = build_dag('demo_daily_006', '35 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_007 = build_dag('demo_daily_007', '42 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_008 = build_dag('demo_daily_008', '49 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_009 = build_dag('demo_daily_009', '56 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_010 = build_dag('demo_daily_010', '3 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_011 = build_dag('demo_daily_011', '10 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_012 = build_dag('demo_daily_012', '17 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_013 = build_dag('demo_daily_013', '24 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_014 = build_dag('demo_daily_014', '31 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_015 = build_dag('demo_daily_015', '38 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_016 = build_dag('demo_daily_016', '45 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_017 = build_dag('demo_daily_017', '52 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_018 = build_dag('demo_daily_018', '59 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_019 = build_dag('demo_daily_019', '6 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_020 = build_dag('demo_daily_020', '13 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_021 = build_dag('demo_daily_021', '20 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_022 = build_dag('demo_daily_022', '27 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_023 = build_dag('demo_daily_023', '34 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_024 = build_dag('demo_daily_024', '41 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_025 = build_dag('demo_daily_025', '48 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_026 = build_dag('demo_daily_026', '55 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_027 = build_dag('demo_daily_027', '2 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_028 = build_dag('demo_daily_028', '9 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_029 = build_dag('demo_daily_029', '16 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_030 = build_dag('demo_daily_030', '23 15 * * *', ['demo', 'daily', 'hour-15'])
