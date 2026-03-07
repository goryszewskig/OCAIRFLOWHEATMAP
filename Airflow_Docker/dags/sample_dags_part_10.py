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

demo_quarterly_011 = build_dag('demo_quarterly_011', '50 7 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_012 = build_dag('demo_quarterly_012', '7 10 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_013 = build_dag('demo_quarterly_013', '24 13 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_014 = build_dag('demo_quarterly_014', '41 16 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_015 = build_dag('demo_quarterly_015', '58 19 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_016 = build_dag('demo_quarterly_016', '15 22 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_017 = build_dag('demo_quarterly_017', '32 1 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_018 = build_dag('demo_quarterly_018', '49 4 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_019 = build_dag('demo_quarterly_019', '6 7 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_quarterly_020 = build_dag('demo_quarterly_020', '23 10 1 1,4,7,10 *', ['demo', 'quarterly'])
demo_weekend_001 = build_dag('demo_weekend_001', '5 4 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_002 = build_dag('demo_weekend_002', '13 8 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_003 = build_dag('demo_weekend_003', '21 12 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_004 = build_dag('demo_weekend_004', '29 16 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_005 = build_dag('demo_weekend_005', '37 20 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_006 = build_dag('demo_weekend_006', '45 0 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_007 = build_dag('demo_weekend_007', '53 4 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_008 = build_dag('demo_weekend_008', '1 8 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_009 = build_dag('demo_weekend_009', '9 12 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_010 = build_dag('demo_weekend_010', '17 16 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_011 = build_dag('demo_weekend_011', '25 20 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_012 = build_dag('demo_weekend_012', '33 0 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_013 = build_dag('demo_weekend_013', '41 4 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_014 = build_dag('demo_weekend_014', '49 8 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_015 = build_dag('demo_weekend_015', '57 12 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_016 = build_dag('demo_weekend_016', '5 16 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_017 = build_dag('demo_weekend_017', '13 20 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_018 = build_dag('demo_weekend_018', '21 0 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_019 = build_dag('demo_weekend_019', '29 4 * * SAT,SUN', ['demo', 'weekend'])
demo_weekend_020 = build_dag('demo_weekend_020', '37 8 * * SAT,SUN', ['demo', 'weekend'])
