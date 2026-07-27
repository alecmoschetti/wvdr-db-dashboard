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


def create_breed(breedname: str):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()
    query = """
            INSERT INTO Breeds (breedName)
            VALUES (%s)
            """
    try:
        cursor.execute(query, (breedname,))
        return cursor.lastrowid
    except Error:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()


def update_breed_by_id(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)
    update_query = """
            UPDATE Breeds
            SET
                breedName = %s
            WHERE
                breedID = %s
            """

    get_one_query = """
            SELECT breedID, breedName FROM Breeds
            WHERE breedID = %s
            """

    try:
        cursor.execute(update_query, (form_data["breedname"], form_data["breed_id"]))
        cursor.execute(get_one_query, (form_data["breed_id"],))
        return cursor.fetchone()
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
    query = """
            DELETE FROM Breeds
            WHERE breedID = %s
            """

    try:
        cursor.execute(query, (breed_id,))
        return cursor.rowcount
    except Error:
        conn.rollback()
        return 0
    finally:
        cursor.close()
        conn.close()
