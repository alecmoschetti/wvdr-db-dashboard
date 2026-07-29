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


def create_adoption(form_data: dict):
    pass


def update_adoption_by_id(foster_id: int, form_data: dict):
    pass
