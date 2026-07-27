from app.data.db import get_db_conn
from mysql.connector import Error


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

    cursor.execute(query)
    dogs = cursor.fetchall()

    cursor.close()
    conn.close()

    return dogs


def create_dog(form_data: dict):
    print(f"[DATA: CREATE DOG] form_data is: {form_data}")
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()
    query = """
            INSERT INTO Dogs (
                dogName,
                gender,
                dateOfBirth,
                primaryBreedID,
                secondaryBreedID
            )
            VALUES (%s, %s, %s, %s, %s)
            """
    values = (
        form_data["dogName"],
        form_data["gender"],
        form_data["dateOfBirth"],
        form_data["primaryBreedID"],
        form_data["secondaryBreedID"],
    )

    try:
        cursor.execute(query, values)
        return cursor.lastrowid
    except Error:
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()


def update_dog_by_id(dog_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)
    update_query = """
                    UPDATE Dogs
                    SET
                        dogName = %s,
                        gender = %s,
                        dateOfBirth = %s,
                        primaryBreedID = %s,
                        secondaryBreedID = %s
                    WHERE dogID = %s
                    """

    get_one_query = """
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
                    WHERE dogID = %s
                    """

    values = (
        form_data["dogName"],
        form_data["gender"],
        form_data["dateOfBirth"],
        form_data["primaryBreedID"],
        form_data["secondaryBreedID"],
        dog_id,
    )

    try:
        cursor.execute(update_query, values)
        cursor.execute(get_one_query, (dog_id,))
        return cursor.fetchone()
    except Error:
        return False
    finally:
        cursor.close()
        conn.close()


def delete_dog_by_id(dog_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()
    query = """
            DELETE FROM Dogs
            WHERE dogID = %s
            """

    try:
        cursor.execute(query, (dog_id,))
        return cursor.rowcount
    except Error:
        conn.rollback()
        return 0
    finally:
        cursor.close()
        conn.close()
