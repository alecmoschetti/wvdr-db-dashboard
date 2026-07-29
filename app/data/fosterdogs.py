from app.data.db import get_db_conn
from mysql.connector import Error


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
                FROM FosterDogs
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


def get_fosterdog(fosterdog_id: int):
    conn = get_db_conn()

    if not conn:
        return None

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
                ON Dogs.secondaryBreedID = SecondaryBreed.breedID
            WHERE FosterDogs.fosterDogID = %s;
            """

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, (fosterdog_id,))
        return cursor.fetchone()
    except Error:
        return None
    finally:
        cursor.close()
        conn.close()


# Only executes if a dog is not currently fostered or adopted.
def create_fosterdog(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    query = """
        INSERT INTO FosterDogs (
            fosterID,
            dogID,
            startDate
        )
        SELECT %s, %s, %s
        WHERE NOT EXISTS (
            SELECT 1
            FROM FosterDogs
            WHERE dogID = %s
              AND endDate IS NULL
        )
        AND NOT EXISTS (
            SELECT 1
            FROM Adoptions
            WHERE dogID = %s
              AND returnDate IS NULL
        );
    """

    print(form_data)

    values = (
        form_data["fosterID"],
        form_data["dogID"],
        form_data["startDate"],
        form_data["dogID"],
        form_data["dogID"],
    )

    try:
        cursor.execute(query, values)

        # Stop if the dog is currently fostered or adopted.
        if cursor.rowcount == 0:
            conn.rollback()
            return None

        new_foster_id = cursor.lastrowid

        conn.commit()

        return new_foster_id

    except Error:
        conn.rollback()
        return None

    finally:
        cursor.close()
        conn.close()


def return_dog(fosterdog_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return False

    query = """
            UPDATE FosterDogs
            SET
                endDate = %s,
                reasonEnded = %s
            WHERE fosterDogID = %s;
            """

    values = (
        form_data.get("endDate"),
        form_data.get("reasonEnded"),
        fosterdog_id,
    )

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(query, values)

        if cursor.rowcount == 0:
            conn.rollback()
            return False

        conn.commit()
        return True

    except Error:
        conn.rollback()
        return False

    finally:
        cursor.close()
        conn.close()


def update_fosterdog(fosterdog_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return False

    cursor = conn.cursor()

    query = """
            UPDATE FosterDogs
            SET
                startDate = %s,
                endDate = %s,
                reasonEnded = %s
            WHERE fosterDogID = %s;
            """

    values = (
        form_data["startDate"],
        form_data.get("endDate"),
        form_data.get("reasonEnded"),
        fosterdog_id,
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
