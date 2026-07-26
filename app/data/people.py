from app.data.db import get_db_conn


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
