from app.data.db import get_db_conn
from mysql.connector import Error


def create_adopter(adopter: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    try:
        args = (
            adopter["personID"],
            adopter["dogSizePreference"],
            adopter["registrationDate"],
            0,
        )
        result = cursor.callproc("sp_adopter_create", args)
        return result[-1]

    except Error:
        return None

    finally:
        cursor.close()
        conn.close()


def get_adopter(adopter_id):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
            SELECT
                adopterID,
                Adopters.personID,
                dogSizePreference,
                registrationDate,
                People.firstName,
                People.lastName
            FROM Adopters
            JOIN People
                ON Adopters.personID = People.personID
            WHERE adopterID = %s
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (adopter_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def get_adopters():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                adopterID,
                People.firstName,
                People.lastName,
                People.phone,
                People.email,
                People.address,
                People.city,
                People.stateChars,
                People.zip,
                dogSizePreference,
                registrationDate
            FROM Adopters
            JOIN People
                ON Adopters.personID = People.personID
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


def get_eligible_adopters():
    """Get all people from People who are not registered as an Adopter"""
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
                        Adopters
                    WHERE
                        Adopters.personID = People.personID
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


def update_adopter_by_id(adopter_id: int, adopter: dict):
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (
            adopter["dogSizePreference"],
            adopter["registrationDate"],
            adopter_id,
            0,
        )
        result = cursor.callproc("sp_adopter_update", args)
        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()


def delete_adopter_by_id(adopter_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (adopter_id, 0)
        result = cursor.callproc("sp_adopter_delete", args)
        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()
