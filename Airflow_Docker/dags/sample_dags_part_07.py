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

demo_monthly_041 = build_dag('demo_monthly_041', '40 10 13 * *', ['demo', 'monthly', 'dom-13'])
demo_monthly_042 = build_dag('demo_monthly_042', '53 15 14 * *', ['demo', 'monthly', 'dom-14'])
demo_monthly_043 = build_dag('demo_monthly_043', '6 20 15 * *', ['demo', 'monthly', 'dom-15'])
demo_monthly_044 = build_dag('demo_monthly_044', '19 1 16 * *', ['demo', 'monthly', 'dom-16'])
demo_monthly_045 = build_dag('demo_monthly_045', '32 6 17 * *', ['demo', 'monthly', 'dom-17'])
demo_monthly_046 = build_dag('demo_monthly_046', '45 11 18 * *', ['demo', 'monthly', 'dom-18'])
demo_monthly_047 = build_dag('demo_monthly_047', '58 16 19 * *', ['demo', 'monthly', 'dom-19'])
demo_monthly_048 = build_dag('demo_monthly_048', '11 21 20 * *', ['demo', 'monthly', 'dom-20'])
demo_monthly_049 = build_dag('demo_monthly_049', '24 2 21 * *', ['demo', 'monthly', 'dom-21'])
demo_monthly_050 = build_dag('demo_monthly_050', '37 7 22 * *', ['demo', 'monthly', 'dom-22'])
demo_weekdays_001 = build_dag('demo_weekdays_001', '10 6 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_002 = build_dag('demo_weekdays_002', '19 8 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_003 = build_dag('demo_weekdays_003', '28 10 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_004 = build_dag('demo_weekdays_004', '37 12 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_005 = build_dag('demo_weekdays_005', '46 14 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_006 = build_dag('demo_weekdays_006', '55 16 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_007 = build_dag('demo_weekdays_007', '4 18 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_008 = build_dag('demo_weekdays_008', '13 20 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_009 = build_dag('demo_weekdays_009', '22 22 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_010 = build_dag('demo_weekdays_010', '31 0 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_011 = build_dag('demo_weekdays_011', '40 2 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_012 = build_dag('demo_weekdays_012', '49 4 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_013 = build_dag('demo_weekdays_013', '58 6 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_014 = build_dag('demo_weekdays_014', '7 8 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_015 = build_dag('demo_weekdays_015', '16 10 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_016 = build_dag('demo_weekdays_016', '25 12 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_017 = build_dag('demo_weekdays_017', '34 14 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_018 = build_dag('demo_weekdays_018', '43 16 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_019 = build_dag('demo_weekdays_019', '52 18 * * MON-FRI', ['demo', 'weekdays'])
demo_weekdays_020 = build_dag('demo_weekdays_020', '1 20 * * MON-FRI', ['demo', 'weekdays'])
