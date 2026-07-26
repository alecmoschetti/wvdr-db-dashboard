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

    cursor.execute(query)
    people = cursor.fetchall()

    cursor.close()
    conn.close()

    return people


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

        cursor.close()
        conn.close()

        return entries_deleted

    except Error:
        return 0
    
    except IntegrityError:
        return 0

    finally:
        cursor.close()
        conn.close()
