from app.data.db import get_db_conn
from mysql.connector import Error


def create_foster(foster: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    try:
        args = (
            foster["personID"],
            foster["isActive"],
            foster["dogSizePreference"],
            foster["registrationDate"],
            0,
        )
        result = cursor.callproc("sp_foster_create", args)

        return result[-1]
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def get_foster(foster_id):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
            SELECT
                fosterID,
                Fosters.personID,
                isActive,
                dogSizePreference,
                registrationDate,
                People.firstName,
                People.lastName
            FROM Fosters
            JOIN People
                ON Fosters.personID = People.personID
            WHERE fosterID = %s
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (foster_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def get_fosters(active_only=False):
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                fosterID,
                People.firstName,
                People.lastName,
                People.phone,
                People.email,
                People.address,
                People.city,
                People.stateChars,
                People.zip,
                isActive,
                dogSizePreference,
                registrationDate
            FROM Fosters
            JOIN People
                ON Fosters.personID = People.personID
            """
    cursor = conn.cursor(dictionary=True)

    if active_only:
        query += " WHERE isActive = 1"

    query += " ORDER BY People.lastName ASC"

    try:
        cursor.execute(query)
        return cursor.fetchall()
    except Error:
        return []
    finally:
        cursor.close()
        conn.close()


def get_eligible_fosters():
    """Get all people from People who are not registered as Fosters"""
    conn = get_db_conn()

    if not conn:
        return []

    # Adapted this query with the NOT EXISTS operator from mysqltutorial.org:
    # https://www.mysqltutorial.org/mysql-basics/mysql-exists/
    # Accessed: Tuesday July 28, 2026
    query = """
            SELECT
                People.personID,
                People.firstName,
                People.lastName
            FROM People
            WHERE
                NOT EXISTS(
                    SELECT
                        1
                    FROM
                        Fosters
                    WHERE
                        Fosters.personID = People.personID
                )
            ORDER BY People.lastName ASC
            """
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query)
        return cursor.fetchall()
    except Error:
        return []
    finally:
        cursor.close()
        conn.close()


def update_foster_by_id(foster_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (
            form_data["isActive"],
            form_data["dogSizePreference"],
            form_data["registrationDate"],
            foster_id,
            0,
        )
        result = cursor.callproc("sp_foster_update", args)

        return result[-1]
    except Error:
        return 0
    finally:
        cursor.close()
        conn.close()


def delete_foster_by_id(foster_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (foster_id, 0)
        result = cursor.callproc("sp_foster_delete", args)

        return result[-1]
    except Error:
        return 0
    finally:
        cursor.close()
        conn.close()
