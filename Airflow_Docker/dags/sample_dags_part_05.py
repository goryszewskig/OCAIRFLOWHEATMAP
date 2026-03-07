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

demo_weekly_041 = build_dag('demo_weekly_041', '20 13 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_042 = build_dag('demo_weekly_042', '31 15 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_043 = build_dag('demo_weekly_043', '42 17 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_044 = build_dag('demo_weekly_044', '53 19 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_045 = build_dag('demo_weekly_045', '4 21 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_046 = build_dag('demo_weekly_046', '15 23 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_047 = build_dag('demo_weekly_047', '26 1 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_048 = build_dag('demo_weekly_048', '37 3 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_049 = build_dag('demo_weekly_049', '48 5 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_050 = build_dag('demo_weekly_050', '59 7 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_051 = build_dag('demo_weekly_051', '10 9 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_052 = build_dag('demo_weekly_052', '21 11 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_053 = build_dag('demo_weekly_053', '32 13 * * WED', ['demo', 'weekly', 'wed'])
demo_weekly_054 = build_dag('demo_weekly_054', '43 15 * * THU', ['demo', 'weekly', 'thu'])
demo_weekly_055 = build_dag('demo_weekly_055', '54 17 * * FRI', ['demo', 'weekly', 'fri'])
demo_weekly_056 = build_dag('demo_weekly_056', '5 19 * * SAT', ['demo', 'weekly', 'sat'])
demo_weekly_057 = build_dag('demo_weekly_057', '16 21 * * SUN', ['demo', 'weekly', 'sun'])
demo_weekly_058 = build_dag('demo_weekly_058', '27 23 * * MON', ['demo', 'weekly', 'mon'])
demo_weekly_059 = build_dag('demo_weekly_059', '38 1 * * TUE', ['demo', 'weekly', 'tue'])
demo_weekly_060 = build_dag('demo_weekly_060', '49 3 * * WED', ['demo', 'weekly', 'wed'])
demo_monthly_001 = build_dag('demo_monthly_001', '0 2 1 * *', ['demo', 'monthly', 'dom-01'])
demo_monthly_002 = build_dag('demo_monthly_002', '13 7 2 * *', ['demo', 'monthly', 'dom-02'])
demo_monthly_003 = build_dag('demo_monthly_003', '26 12 3 * *', ['demo', 'monthly', 'dom-03'])
demo_monthly_004 = build_dag('demo_monthly_004', '39 17 4 * *', ['demo', 'monthly', 'dom-04'])
demo_monthly_005 = build_dag('demo_monthly_005', '52 22 5 * *', ['demo', 'monthly', 'dom-05'])
demo_monthly_006 = build_dag('demo_monthly_006', '5 3 6 * *', ['demo', 'monthly', 'dom-06'])
demo_monthly_007 = build_dag('demo_monthly_007', '18 8 7 * *', ['demo', 'monthly', 'dom-07'])
demo_monthly_008 = build_dag('demo_monthly_008', '31 13 8 * *', ['demo', 'monthly', 'dom-08'])
demo_monthly_009 = build_dag('demo_monthly_009', '44 18 9 * *', ['demo', 'monthly', 'dom-09'])
demo_monthly_010 = build_dag('demo_monthly_010', '57 23 10 * *', ['demo', 'monthly', 'dom-10'])
