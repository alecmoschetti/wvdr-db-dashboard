from app.data.db import get_db_conn
from mysql.connector import Error


def get_foster(foster_id):
    pass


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


def create_foster(form_data: dict):
    pass


def update_foster_by_id(foster_id: int, form_data: dict):
    pass


def delete_foster_by_id(foster_id: int) -> int:
    pass
