from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

dag = DAG(
    'etl_dag',
    default_args=default_args,
    description='ETL pipeline',
    schedule_interval=timedelta(minutes=1),
    start_date=datetime(2026, 7, 1),
    catchup=False,
)

run_etl = BashOperator(
    task_id='run_etl',
    bash_command='bash /home/ubuntu/airflow/dags/wrapper_script.sh ',
    dag=dag,
)