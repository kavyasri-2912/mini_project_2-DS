import psycopg2
import pandas as pd


def get_connection():
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="my_database",
        user="postgres",
        password="data123"
    )
    return connection


def run_query(query):

    conn = get_connection()

    df = pd.read_sql(query, conn)

    conn.close()

    return df

