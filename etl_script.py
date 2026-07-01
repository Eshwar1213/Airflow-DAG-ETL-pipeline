import pymysql
import pandas as pd
from datetime import datetime
import os

def fetch_data_from_mysql():
    mysql_config = {
        'host': 'localhost',
        'user': 'root',
        'password': 'root',
        'database': 'sample_database'
    }

    connection = pymysql.connect(**mysql_config)
    query = 'SELECT * FROM sample_data'
    df = pd.read_sql(query,connection)
    connection.close()
    return df

def transform(df):
    transformed_df = df[df['age']>30]
    return transformed_df

def write_data_to_file(df):
    output_dir = '/home/ubuntu/extract'
    os.makedirs(output_dir,exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    filename = f'etl_output_{timestamp}.csv'
    filepath = os.path.join(output_dir,filename)
    df.to_csv(filepath, index=False)
    print(f'Data written to {filepath}')
          

def etl_process():
    df = fetch_data_from_mysql()
    transformed_df = transform(df)
    write_data_to_file(transformed_df)

if __name__ == '__main__':
    etl_process()
