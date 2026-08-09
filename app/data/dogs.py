from app.data.db import get_db_conn
from mysql.connector import Error


def create_dog(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    try:
        args = (
            form_data["dogName"],
            form_data["gender"],
            form_data["dateOfBirth"],
            form_data["primaryBreedID"],
            form_data["secondaryBreedID"],
            0,
        )

        result = cursor.callproc("sp_dog_create", args)

        return result[-1]

    except Error:
        return None

    finally:
        cursor.close()
        conn.close()


def get_dog(dog_id):
    conn = get_db_conn()

    if not conn:
        return None

    query = """
             SELECT
                dogID,
                dogName,
                gender,
                dateOfBirth,
                Dogs.primaryBreedID,
                Dogs.secondaryBreedID,
                PrimaryBreed.breedName as primaryBreed,
                SecondaryBreed.breedName as secondaryBreed
            FROM Dogs
            JOIN Breeds AS PrimaryBreed
                ON Dogs.primaryBreedID = PrimaryBreed.breedID
            LEFT JOIN Breeds AS SecondaryBreed
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID
            WHERE dogID = %s
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (dog_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


def get_dogs():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
        SELECT
            dogID,
            dogName,
            gender,
            dateOfBirth,
            PrimaryBreed.breedName as primaryBreed,
            SecondaryBreed.breedName as secondaryBreed
        FROM Dogs
        JOIN Breeds AS PrimaryBreed
            ON Dogs.primaryBreedID = PrimaryBreed.breedID
        LEFT JOIN Breeds AS SecondaryBreed
            ON Dogs.secondaryBreedID = SecondaryBreed.breedID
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


def update_dog_by_id(dog_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        args = (
            form_data["dogName"],
            form_data["gender"],
            form_data["dateOfBirth"],
            form_data["primaryBreedID"],
            form_data["secondaryBreedID"],
            dog_id,
            0,
        )

        result = cursor.callproc("sp_dog_update", args)

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()


def delete_dog_by_id(dog_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        result = cursor.callproc(
            "sp_dog_delete",
            (dog_id, 0),
        )

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()
