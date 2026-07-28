from app.data.db import get_db_conn
from mysql.connector import Error


def get_fosterdogs():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                FosterDogs.fosterDogID,
                CONCAT(People.firstName,' ', People.lastName) AS fullName,
                People.phone,
                People.email,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                FosterDogs.startDate,
                FosterDogs.endDate,
                FosterDogs.reasonEnded
            FROM FosterDogs
            JOIN Fosters
                ON FosterDogs.fosterID = Fosters.fosterID
            JOIN People
                ON Fosters.personId = People.personID
            JOIN Dogs
                ON FosterDogs.dogID = Dogs.dogID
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


def create_fosterdog(form_data: dict):
    pass


def update_fosterdog_by_id(foster_id: int, form_data: dict):
    pass
