"""
This module is the CRUD data layer for the Breeds entity.

Sources:
[1] https://dev.mysql.com/doc/connector-python/en/connector-python-api-mysqlcursor-callproc.html
[2] https://stackoverflow.com/questions/15320265/cannot-return-results-from-stored-procedure-using-python-cursor
"""

from app.data.db import get_db_conn
from mysql.connector import Error


def get_breed(breed_id):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
            SELECT breedID, breedName FROM Breeds
            WHERE breedID = %s
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (breed_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def get_breeds():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT breedID, breedName FROM Breeds
            ORDER BY breedName ASC
            """
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query)
        return cursor.fetchall()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def create_breed(breed_name: str):
    """
    This function calls the stored procedure to insert
    the passed breed name argument into the Breeds table.

    The use of result variable was based on the
    MySQL Connector Developmer docs [2]
    """
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    try:
        args = (breed_name, (0, "INT"))
        result = cursor.callproc("sp_breed_create", args)
        return result[1]  # The OUT var for ID is the 2nd argument; hence 1st index.
    except Error:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()


def update_breed_by_id(form_data: dict):
    """
    This function calls the stored procedure to update
    a breed record in the Breeds table based on the
    form_data dictionary argument.

    The stored_results() method was adapted from a stackoverflow answer [2]
    about returning results from a stored procedure with a Python cursor.
    Date accessed: Wednesday, August 5th, 2026
    """
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)

    try:
        args = (form_data["breedName"], form_data["breedID"])
        cursor.callproc("sp_breed_update", args)

        for result in cursor.stored_results():
            # stored_results() returns a generator over the result tuples
            return result.fetchone()
    except Error:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()


def delete_breed_by_id(breed_id: int) -> int:
    """
    Deletes a breed record from the DB and returns 1 for success
    and 0 for failure
    """
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        cursor.callproc("sp_breed_delete", (breed_id,))
        for result in cursor.stored_results():
            return result.fetchone()
    except Error:
        conn.rollback()
        return 0
    finally:
        cursor.close()
        conn.close()
