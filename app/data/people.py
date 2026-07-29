from app.data.db import get_db_conn
from mysql.connector import Error, IntegrityError


def get_people():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
        SELECT personID, firstName, lastName, phone, email,
        address, city, stateChars, zip, notes,

        EXISTS (
            SELECT 1
            FROM Adopters
            WHERE Adopters.personID = People.personID
        ) as isAdopter,

        EXISTS (
            SELECT 1
            FROM Fosters
            WHERE Fosters.personID = People.personID
        ) as isFoster,

        dateCreated
        FROM People
        """
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query)
        people = cursor.fetchall()

        return people

    except Error:
        return []

    finally:
        cursor.close()
        conn.close()


def get_person(person_id: int):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
        SELECT
            personID,
            firstName,
            lastName,
            phone,
            email,
            address,
            city,
            stateChars,
            zip,
            notes
        FROM People
        WHERE personID = %s
    """
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (person_id,))
        person = cursor.fetchone()

        return person

    except Error:
        return None

    finally:
        cursor.close()
        conn.close()


def update_person(person_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return False

    cursor = conn.cursor()

    query = """
            UPDATE People
            SET
                firstName = %s,
                lastName = %s,
                phone = %s,
                email = %s,
                address = %s,
                city = %s,
                stateChars = %s,
                zip = %s,
                notes = %s
            WHERE personID = %s
            """

    values = (
        form_data["firstName"],
        form_data["lastName"],
        form_data["phone"],
        form_data["email"],
        form_data["address"],
        form_data["city"],
        form_data["stateChars"],
        form_data["zip"],
        form_data["notes"],
        person_id,
    )

    try:
        cursor.execute(query, values)
        conn.commit()

        return True

    except Error:
        return False

    finally:
        cursor.close()
        conn.close()


def delete_person(person_id: int):
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        query = """
            DELETE FROM People
            WHERE personID = %s
        """

        cursor.execute(query, (person_id,))
        conn.commit()

        entries_deleted = cursor.rowcount

        return entries_deleted

    except Error:
        conn.rollback()
        return 0

    except IntegrityError:
        conn.rollback()
        return 0

    finally:
        cursor.close()
        conn.close()


def create_person(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    query = """
        INSERT INTO People (
            firstName,
            lastName,
            phone,
            email,
            address,
            city,
            stateChars,
            zip,
            notes,
            dateCreated
        )
        VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        form_data["firstName"],
        form_data["lastName"],
        form_data["phone"],
        form_data["email"],
        form_data["address"],
        form_data["city"],
        form_data["stateChars"],
        form_data["zip"],
        form_data["notes"],
        form_data["dateCreated"],
    )

    try:
        cursor.execute(query, values)
        conn.commit()

        return cursor.lastrowid

    except Error:
        conn.rollback()
        return None

    finally:
        cursor.close()
        conn.close()
