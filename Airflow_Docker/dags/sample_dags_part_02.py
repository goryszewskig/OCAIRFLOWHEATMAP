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

demo_daily_031 = build_dag('demo_daily_031', '30 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_032 = build_dag('demo_daily_032', '37 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_033 = build_dag('demo_daily_033', '44 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_034 = build_dag('demo_daily_034', '51 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_035 = build_dag('demo_daily_035', '58 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_036 = build_dag('demo_daily_036', '5 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_037 = build_dag('demo_daily_037', '12 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_038 = build_dag('demo_daily_038', '19 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_039 = build_dag('demo_daily_039', '26 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_040 = build_dag('demo_daily_040', '33 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_041 = build_dag('demo_daily_041', '40 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_042 = build_dag('demo_daily_042', '47 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_043 = build_dag('demo_daily_043', '54 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_044 = build_dag('demo_daily_044', '1 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_045 = build_dag('demo_daily_045', '8 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_046 = build_dag('demo_daily_046', '15 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_047 = build_dag('demo_daily_047', '22 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_048 = build_dag('demo_daily_048', '29 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_049 = build_dag('demo_daily_049', '36 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_050 = build_dag('demo_daily_050', '43 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_051 = build_dag('demo_daily_051', '50 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_052 = build_dag('demo_daily_052', '57 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_053 = build_dag('demo_daily_053', '4 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_054 = build_dag('demo_daily_054', '11 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_055 = build_dag('demo_daily_055', '18 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_056 = build_dag('demo_daily_056', '25 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_057 = build_dag('demo_daily_057', '32 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_058 = build_dag('demo_daily_058', '39 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_059 = build_dag('demo_daily_059', '46 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_060 = build_dag('demo_daily_060', '53 9 * * *', ['demo', 'daily', 'hour-09'])
