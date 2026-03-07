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

demo_daily_061 = build_dag('demo_daily_061', '0 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_062 = build_dag('demo_daily_062', '7 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_063 = build_dag('demo_daily_063', '14 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_064 = build_dag('demo_daily_064', '21 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_065 = build_dag('demo_daily_065', '28 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_066 = build_dag('demo_daily_066', '35 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_067 = build_dag('demo_daily_067', '42 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_068 = build_dag('demo_daily_068', '49 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_069 = build_dag('demo_daily_069', '56 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_070 = build_dag('demo_daily_070', '3 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_071 = build_dag('demo_daily_071', '10 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_072 = build_dag('demo_daily_072', '17 21 * * *', ['demo', 'daily', 'hour-21'])
demo_daily_073 = build_dag('demo_daily_073', '24 0 * * *', ['demo', 'daily', 'hour-00'])
demo_daily_074 = build_dag('demo_daily_074', '31 3 * * *', ['demo', 'daily', 'hour-03'])
demo_daily_075 = build_dag('demo_daily_075', '38 6 * * *', ['demo', 'daily', 'hour-06'])
demo_daily_076 = build_dag('demo_daily_076', '45 9 * * *', ['demo', 'daily', 'hour-09'])
demo_daily_077 = build_dag('demo_daily_077', '52 12 * * *', ['demo', 'daily', 'hour-12'])
demo_daily_078 = build_dag('demo_daily_078', '59 15 * * *', ['demo', 'daily', 'hour-15'])
demo_daily_079 = build_dag('demo_daily_079', '6 18 * * *', ['demo', 'daily', 'hour-18'])
demo_daily_080 = build_dag('demo_daily_080', '13 21 * * *', ['demo', 'daily', 'hour-21'])
demo_weekly_001 = build_dag('demo_weekly_001', '0 5 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_002 = build_dag('demo_weekly_002', '11 7 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_003 = build_dag('demo_weekly_003', '22 9 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_004 = build_dag('demo_weekly_004', '33 11 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_005 = build_dag('demo_weekly_005', '44 13 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_006 = build_dag('demo_weekly_006', '55 15 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_007 = build_dag('demo_weekly_007', '6 17 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_008 = build_dag('demo_weekly_008', '17 19 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_009 = build_dag('demo_weekly_009', '28 21 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_010 = build_dag('demo_weekly_010', '39 23 * * TUE', ['demo', 'weekly', 'tue'])
