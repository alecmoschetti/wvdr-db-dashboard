from app.data.db import get_db_conn
from mysql.connector import Error


def tuple_to_breedname(tup):
    id, breedname = tup
    return {"id": id, "name": breedname}


def get_breeds():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT breedID, breedName FROM Breeds
            ORDER BY breedName ASC
            """
    cursor = conn.cursor()

    cursor.execute(query)
    breeds = cursor.fetchall()

    cursor.close()
    conn.close()

    return [tuple_to_breedname(row) for row in breeds]


def create_breed(breedname: str):
    conn = get_db_conn()

    if not conn:
        return 0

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
