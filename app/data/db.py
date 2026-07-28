# This module is adapted from the FastAPI and MySQL blog post from:
# https://tecadmin.net/working-with-python-fastapi-and-mysql/
# Date accessed: July 25, 2026
import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import errorcode

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DB = os.getenv("MYSQL_DB")
# Might need a PORT variable here in the future


def get_db_conn():
    """
    Create and return a connection object which holds the MySQL server connection
    to then create cursors with via the `cursor()` method.
    Returns None on failure.
    """
    # The following error handling try/except block adapted from:
    # https://dev.mysql.com/doc/connector-python/en/connector-python-example-connecting.html
    try:
        return mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DB,
            autocommit=True,
        )
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("[DB CONNECTION ERROR] Incorrect username or password")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("[DB CONNECTION ERROR] No db found")
        else:
            print(err)

        return None


def reset_db():
    """
    This is a stub for a RESET of the db from ddl.sql.
    It's not needed yet, but for future project steps it will be.
    """
    conn = get_db_conn()
    if conn:
        cursor = conn.cursor()

        # open ddl file
        # execute each query in file

        cursor.close()
        conn.close()
