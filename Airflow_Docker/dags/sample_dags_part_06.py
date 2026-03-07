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

demo_monthly_011 = build_dag('demo_monthly_011', '10 4 11 * *', ['demo', 'monthly', 'dom-11'])
demo_monthly_012 = build_dag('demo_monthly_012', '23 9 12 * *', ['demo', 'monthly', 'dom-12'])
demo_monthly_013 = build_dag('demo_monthly_013', '36 14 13 * *', ['demo', 'monthly', 'dom-13'])
demo_monthly_014 = build_dag('demo_monthly_014', '49 19 14 * *', ['demo', 'monthly', 'dom-14'])
demo_monthly_015 = build_dag('demo_monthly_015', '2 0 15 * *', ['demo', 'monthly', 'dom-15'])
demo_monthly_016 = build_dag('demo_monthly_016', '15 5 16 * *', ['demo', 'monthly', 'dom-16'])
demo_monthly_017 = build_dag('demo_monthly_017', '28 10 17 * *', ['demo', 'monthly', 'dom-17'])
demo_monthly_018 = build_dag('demo_monthly_018', '41 15 18 * *', ['demo', 'monthly', 'dom-18'])
demo_monthly_019 = build_dag('demo_monthly_019', '54 20 19 * *', ['demo', 'monthly', 'dom-19'])
demo_monthly_020 = build_dag('demo_monthly_020', '7 1 20 * *', ['demo', 'monthly', 'dom-20'])
demo_monthly_021 = build_dag('demo_monthly_021', '20 6 21 * *', ['demo', 'monthly', 'dom-21'])
demo_monthly_022 = build_dag('demo_monthly_022', '33 11 22 * *', ['demo', 'monthly', 'dom-22'])
demo_monthly_023 = build_dag('demo_monthly_023', '46 16 23 * *', ['demo', 'monthly', 'dom-23'])
demo_monthly_024 = build_dag('demo_monthly_024', '59 21 24 * *', ['demo', 'monthly', 'dom-24'])
demo_monthly_025 = build_dag('demo_monthly_025', '12 2 25 * *', ['demo', 'monthly', 'dom-25'])
demo_monthly_026 = build_dag('demo_monthly_026', '25 7 26 * *', ['demo', 'monthly', 'dom-26'])
demo_monthly_027 = build_dag('demo_monthly_027', '38 12 27 * *', ['demo', 'monthly', 'dom-27'])
demo_monthly_028 = build_dag('demo_monthly_028', '51 17 28 * *', ['demo', 'monthly', 'dom-28'])
demo_monthly_029 = build_dag('demo_monthly_029', '4 22 1 * *', ['demo', 'monthly', 'dom-01'])
demo_monthly_030 = build_dag('demo_monthly_030', '17 3 2 * *', ['demo', 'monthly', 'dom-02'])
demo_monthly_031 = build_dag('demo_monthly_031', '30 8 3 * *', ['demo', 'monthly', 'dom-03'])
demo_monthly_032 = build_dag('demo_monthly_032', '43 13 4 * *', ['demo', 'monthly', 'dom-04'])
demo_monthly_033 = build_dag('demo_monthly_033', '56 18 5 * *', ['demo', 'monthly', 'dom-05'])
demo_monthly_034 = build_dag('demo_monthly_034', '9 23 6 * *', ['demo', 'monthly', 'dom-06'])
demo_monthly_035 = build_dag('demo_monthly_035', '22 4 7 * *', ['demo', 'monthly', 'dom-07'])
demo_monthly_036 = build_dag('demo_monthly_036', '35 9 8 * *', ['demo', 'monthly', 'dom-08'])
demo_monthly_037 = build_dag('demo_monthly_037', '48 14 9 * *', ['demo', 'monthly', 'dom-09'])
demo_monthly_038 = build_dag('demo_monthly_038', '1 19 10 * *', ['demo', 'monthly', 'dom-10'])
demo_monthly_039 = build_dag('demo_monthly_039', '14 0 11 * *', ['demo', 'monthly', 'dom-11'])
demo_monthly_040 = build_dag('demo_monthly_040', '27 5 12 * *', ['demo', 'monthly', 'dom-12'])
