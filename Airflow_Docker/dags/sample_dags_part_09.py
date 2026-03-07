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

demo_intraday_011 = build_dag('demo_intraday_011', '0 */4 * * *', ['demo', 'intraday'])
demo_intraday_012 = build_dag('demo_intraday_012', '30 */4 * * *', ['demo', 'intraday'])
demo_intraday_013 = build_dag('demo_intraday_013', '0 */6 * * *', ['demo', 'intraday'])
demo_intraday_014 = build_dag('demo_intraday_014', '15 */6 * * *', ['demo', 'intraday'])
demo_intraday_015 = build_dag('demo_intraday_015', '0 */8 * * *', ['demo', 'intraday'])
demo_intraday_016 = build_dag('demo_intraday_016', '0 * * * *', ['demo', 'intraday'])
demo_intraday_017 = build_dag('demo_intraday_017', '15 * * * *', ['demo', 'intraday'])
demo_intraday_018 = build_dag('demo_intraday_018', '30 * * * *', ['demo', 'intraday'])
demo_intraday_019 = build_dag('demo_intraday_019', '45 * * * *', ['demo', 'intraday'])
demo_intraday_020 = build_dag('demo_intraday_020', '0 */2 * * *', ['demo', 'intraday'])
demo_intraday_021 = build_dag('demo_intraday_021', '20 */2 * * *', ['demo', 'intraday'])
demo_intraday_022 = build_dag('demo_intraday_022', '40 */2 * * *', ['demo', 'intraday'])
demo_intraday_023 = build_dag('demo_intraday_023', '0 */3 * * *', ['demo', 'intraday'])
demo_intraday_024 = build_dag('demo_intraday_024', '15 */3 * * *', ['demo', 'intraday'])
demo_intraday_025 = build_dag('demo_intraday_025', '30 */3 * * *', ['demo', 'intraday'])
demo_intraday_026 = build_dag('demo_intraday_026', '0 */4 * * *', ['demo', 'intraday'])
demo_intraday_027 = build_dag('demo_intraday_027', '30 */4 * * *', ['demo', 'intraday'])
demo_intraday_028 = build_dag('demo_intraday_028', '0 */6 * * *', ['demo', 'intraday'])
demo_intraday_029 = build_dag('demo_intraday_029', '15 */6 * * *', ['demo', 'intraday'])
demo_intraday_030 = build_dag('demo_intraday_030', '0 */8 * * *', ['demo', 'intraday'])
demo_quarterly_001 = build_dag('demo_quarterly_001', '0 1 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_002 = build_dag('demo_quarterly_002', '17 4 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_003 = build_dag('demo_quarterly_003', '34 7 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_004 = build_dag('demo_quarterly_004', '51 10 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_005 = build_dag('demo_quarterly_005', '8 13 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_006 = build_dag('demo_quarterly_006', '25 16 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_007 = build_dag('demo_quarterly_007', '42 19 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_008 = build_dag('demo_quarterly_008', '59 22 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_009 = build_dag('demo_quarterly_009', '16 1 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_010 = build_dag('demo_quarterly_010', '33 4 1 1,4,7,10 *', ['demo', 'quarterly'])
