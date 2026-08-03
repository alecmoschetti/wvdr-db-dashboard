from app.data.db import get_db_conn
from mysql.connector import Error


def reset_db():
    """
    This function was adapted from the MySQL tutorial page detailing how to call
    a stored procedure in Python.
    URL:
    https://www.mysqltutorial.org/python-mysql/calling-mysql-stored-procedures-python/
    Date Accessed: Monday August 3rd, 2026
    """
    try:
        conn = get_db_conn()

        if not conn:
            return False

        cursor = conn.cursor()
        cursor.callproc("sp_reset")

        return True
    except Error:
        return False
    finally:
        cursor.close()
        conn.close()
