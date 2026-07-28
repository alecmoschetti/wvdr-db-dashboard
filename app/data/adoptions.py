from app.data.db import get_db_conn
from mysql.connector import Error


def get_adoptions():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                Adoptions.adoptionID,
                CONCAT(People.firstName,' ', People.lastName) AS fullName,
                People.phone,
                People.email,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                Adoptions.adoptionDate,
                Adoptions.returnDate,
                Adoptions.returnReason
            FROM Adoptions
            JOIN Adopters
                ON Adoptions.adopterID = Adopters.adopterID
            JOIN People
                ON Adopters.personId = People.personID
            JOIN Dogs
                ON Adoptions.dogID = Dogs.dogID
            JOIN Breeds AS PrimaryBreed
                ON Dogs.primaryBreedID = PrimaryBreed.breedID
            LEFT JOIN Breeds as SecondaryBreed
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID;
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


def get_adoption(adoption_id: int):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
            SELECT
                Adoptions.adoptionID,
                CONCAT(People.firstName,' ', People.lastName) AS fullName,
                People.phone,
                People.email,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                Adoptions.adoptionDate,
                Adoptions.returnDate,
                Adoptions.returnReason
            FROM Adoptions
            JOIN Adopters
                ON Adoptions.adopterID = Adopters.adopterID
            JOIN People
                ON Adopters.personId = People.personID
            JOIN Dogs
                ON Adoptions.dogID = Dogs.dogID
            JOIN Breeds AS PrimaryBreed
                ON Dogs.primaryBreedID = PrimaryBreed.breedID
            LEFT JOIN Breeds as SecondaryBreed
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID
            WHERE Adoptions.adoptionID = %s;
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (adoption_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def update_adoption(adoption_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return False

    cursor = conn.cursor()

    query = """
            UPDATE Adoptions
            SET
                adoptionDate = %s,
                returnDate = %s,
                returnReason = %s
                WHERE adoptionID = %s
            """

    values = (
        form_data["adoptionDate"],
        form_data.get("returnDate"),
        form_data.get("returnReason"),
        adoption_id,
    )

    try:
        cursor.execute(query, values)
        conn.commit()

        return True

    except Error:
        conn.rollback()
        return False

    finally:
        cursor.close()
        conn.close()


def create_adoption(form_data: dict):
    pass
