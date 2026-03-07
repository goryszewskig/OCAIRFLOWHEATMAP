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

demo_weekdays_021 = build_dag('demo_weekdays_021', '10 22 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_022 = build_dag('demo_weekdays_022', '19 0 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_023 = build_dag('demo_weekdays_023', '28 2 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_024 = build_dag('demo_weekdays_024', '37 4 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_025 = build_dag('demo_weekdays_025', '46 6 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_026 = build_dag('demo_weekdays_026', '55 8 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_027 = build_dag('demo_weekdays_027', '4 10 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_028 = build_dag('demo_weekdays_028', '13 12 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_029 = build_dag('demo_weekdays_029', '22 14 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_030 = build_dag('demo_weekdays_030', '31 16 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_031 = build_dag('demo_weekdays_031', '40 18 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_032 = build_dag('demo_weekdays_032', '49 20 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_033 = build_dag('demo_weekdays_033', '58 22 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_034 = build_dag('demo_weekdays_034', '7 0 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_035 = build_dag('demo_weekdays_035', '16 2 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_036 = build_dag('demo_weekdays_036', '25 4 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_037 = build_dag('demo_weekdays_037', '34 6 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_038 = build_dag('demo_weekdays_038', '43 8 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_039 = build_dag('demo_weekdays_039', '52 10 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_040 = build_dag('demo_weekdays_040', '1 12 * * MON-FRI', ['demo', 'weekdays'])
demo_intraday_001 = build_dag('demo_intraday_001', '0 * * * *', ['demo', 'intraday'])
demo_intraday_002 = build_dag('demo_intraday_002', '15 * * * *', ['demo', 'intraday'])
demo_intraday_003 = build_dag('demo_intraday_003', '30 * * * *', ['demo', 'intraday'])
demo_intraday_004 = build_dag('demo_intraday_004', '45 * * * *', ['demo', 'intraday'])
demo_intraday_005 = build_dag('demo_intraday_005', '0 */2 * * *', ['demo', 'intraday'])
demo_intraday_006 = build_dag('demo_intraday_006', '20 */2 * * *', ['demo', 'intraday'])
demo_intraday_007 = build_dag('demo_intraday_007', '40 */2 * * *', ['demo', 'intraday'])
demo_intraday_008 = build_dag('demo_intraday_008', '0 */3 * * *', ['demo', 'intraday'])
demo_intraday_009 = build_dag('demo_intraday_009', '15 */3 * * *', ['demo', 'intraday'])
demo_intraday_010 = build_dag('demo_intraday_010', '30 */3 * * *', ['demo', 'intraday'])
