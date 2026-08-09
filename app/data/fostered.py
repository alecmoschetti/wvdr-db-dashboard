from app.data.db import get_db_conn
from mysql.connector import Error


# Only executes if a dog is not currently fostered or adopted.
def create_fostered(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    try:
        args = (
            form_data["fosterID"],
            form_data["dogID"],
            form_data["startDate"],
            0,
        )

        result = cursor.callproc("sp_fostered_create", args)

        return result[-1]

    except Error:
        return None

    finally:
        cursor.close()
        conn.close()


def get_fosterable_dogs():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                Dogs.dogID,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                Dogs.dateOfBirth
            FROM Dogs
            JOIN Breeds as PrimaryBreed
                ON Dogs.primaryBreedID = PrimaryBreed.breedID
            LEFT JOIN Breeds as SecondaryBreed
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID
            WHERE NOT EXISTS (
                SELECT 1
                FROM Fostered
                WHERE dogID = Dogs.dogID
                AND endDate IS NULL
            )
            AND NOT EXISTS (
                SELECT 1
                FROM Adoptions
                WHERE dogID = Dogs.dogID
                AND returnDate IS NULL
            );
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


def get_dogs_in_foster():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                Fostered.fosteredID,
                Fostered.fosterID,
                Fostered.dogID,
                CONCAT(People.firstName,' ', People.lastName) AS fullName,
                People.phone,
                People.email,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                Fostered.startDate,
                Fostered.endDate,
                Fostered.reasonEnded
            FROM Fostered
            JOIN Fosters
                ON Fostered.fosterID = Fosters.fosterID
            JOIN People
                ON Fosters.personId = People.personID
            JOIN Dogs
                ON Fostered.dogID = Dogs.dogID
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


def get_dog_in_foster(fostered_id: int):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
            SELECT
                Fostered.fosteredID,
                Fostered.fosterID,
                Fostered.dogID,
                CONCAT(People.firstName,' ', People.lastName) AS fullName,
                People.phone,
                People.email,
                Dogs.dogName,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed,
                Fostered.startDate,
                Fostered.endDate,
                Fostered.reasonEnded
            FROM Fostered
            JOIN Fosters
                ON Fostered.fosterID = Fosters.fosterID
            JOIN People
                ON Fosters.personId = People.personID
            JOIN Dogs
                ON Fostered.dogID = Dogs.dogID
            JOIN Breeds AS PrimaryBreed
                ON Dogs.primaryBreedID = PrimaryBreed.breedID
            LEFT JOIN Breeds as SecondaryBreed
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID
            WHERE Fostered.fosteredID = %s;
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (fostered_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def update_fostered(fostered_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (
            form_data["fosterID"],
            form_data["dogID"],
            form_data["startDate"],
            form_data.get("endDate"),
            form_data.get("reasonEnded"),
            fostered_id,
            0,
        )
        result = cursor.callproc("sp_fostered_update", args)

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()


def return_dog(fostered_id: int, form_data: dict):
    fostered = get_dog_in_foster(fostered_id)

    if fostered is None:
        return 0

    fostered["endDate"] = form_data["endDate"]
    fostered["reasonEnded"] = form_data.get("reasonEnded")

    return update_fostered(fostered_id, fostered)


def delete_fostered(fostered_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (fostered_id, 0)
        result = cursor.callproc("sp_fostered_delete", args)

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()
