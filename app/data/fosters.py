from app.data.db import get_db_conn
from mysql.connector import Error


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
                People.firstName,
                People.lastName
            FROM Fosters
            LEFT JOIN People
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


def get_fosters():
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
            LEFT JOIN People
                ON Fosters.personID = People.personID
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


def get_eligible_fosters():
    """Get all people from Peoples are not currently registered as Fosters"""
    conn = get_db_conn()

    if not conn:
        return []

    # Adapted this query with the NOT EXISTS operator from the mysqltutorial.org page:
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


def create_foster(foster: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()
    query = """
            INSERT INTO Fosters (
                personID,
                isActive,
                dogSizePreference,
                registrationDate
            )
            VALUES (%s, %s, %s, %s)"""

    values = (
        foster["personID"],
        foster["isActive"],
        foster["dogSizePreference"],
        foster["registrationDate"],
    )

    try:
        cursor.execute(query, values)
        return cursor.lastrowid
    except Error:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()


def update_foster_by_id(foster_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)
    query = """
                    UPDATE Fosters
                    SET
                        isActive = %s,
                        dogSizePreference = %s,
                        registrationDate = %s
                    WHERE fosterID = %s
                    """
    values = (
        form_data["isActive"],
        form_data["dogSizePreference"],
        form_data["registrationDate"],
        foster_id,
    )

    try:
        cursor.execute(query, values)
        return True
    except Error:
        return False
    finally:
        cursor.close()
        conn.close()


def delete_foster_by_id(foster_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()
    query = """
            DELETE FROM Fosters
            WHERE fosterID = %s
            """

    try:
        cursor.execute(query, (foster_id,))
        return cursor.rowcount
    except Error:
        conn.rollback()
        return 0
    finally:
        cursor.close()
        conn.close()
