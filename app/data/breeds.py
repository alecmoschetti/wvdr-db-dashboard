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


def create_breed(breed_name: str) -> int | None:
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
        args = (breed_name, 0)
        result = cursor.callproc("sp_breed_create", args)
        return result[-1]  # The last parameter is the OUT parameter.
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def update_breed_by_id(form_data: dict) -> int:
    """
    This function calls the stored procedure to update
    a breed record in the Breeds table based on the
    form_data dictionary argument. Returns 1 for success and 0 on failure.

    Date accessed: Wednesday, August 5th, 2026
    """
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (form_data["breedName"], form_data["breedID"], 0)
        result = cursor.callproc("sp_breed_update", args)

        return result[-1]
    except Error:
        return 0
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
        args = (breed_id, 0)
        result = cursor.callproc("sp_breed_delete", args)
        
        return result[-1]
    except Error:
        return 0
    finally:
        cursor.close()
        conn.close()
