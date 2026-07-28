from app.data.db import get_db_conn
from mysql.connector import Error


def get_adopter(adopter_id):
    pass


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
            LEFT JOIN People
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


def create_adopter(form_data: dict):
    pass


def update_adopter_by_id(adopter_id: int, form_data: dict):
    pass


def delete_adopter_by_id(adopter_id: int) -> int:
    pass
