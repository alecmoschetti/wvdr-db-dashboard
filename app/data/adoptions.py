from app.data.db import get_db_conn
from mysql.connector import Error


def get_adoptable_dogs():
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
                FROM Adoptions
                WHERE Dogs.dogID = Adoptions.dogID
                AND Adoptions.returnDate IS NULL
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


def get_adoptions():
    conn = get_db_conn()

    if not conn:
        return []

    query = """
            SELECT
                Adoptions.adoptionID,
                Adoptions.adopterID,
                Adoptions.dogID,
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
                Adoptions.adopterID,
                Adoptions.dogID,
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
        return 0

    cursor = conn.cursor()

    try:
        args = (
            form_data["dogID"],
            form_data["adopterID"],
            form_data["adoptionDate"],
            form_data.get("returnDate"),
            form_data.get("returnReason"),
            adoption_id,
            0,
        )

        result = cursor.callproc("sp_adoption_update", args)

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()


def return_dog(adoption_id: int, form_data: dict):
    conn = get_db_conn()

    if not conn:
        return 0

    adoption = get_adoption(adoption_id)

    if adoption is None:
        return 0

    adoption["returnDate"] = form_data["returnDate"]
    adoption["returnReason"] = form_data.get("returnReason")

    return update_adoption(adoption_id, adoption)


def create_adoption(form_data: dict):
    conn = get_db_conn()

    if not conn:
        return None

    cursor = conn.cursor()

    query = """
        INSERT INTO Adoptions (
            dogID,
            adopterID,
            adoptionDate
        )
        SELECT %s, %s, %s
        WHERE NOT EXISTS (
            SELECT 1
            FROM Adoptions
            WHERE dogID = %s AND returnDate IS NULL
            );
            """

    adoption_values = (
        form_data["dogID"],
        form_data["adopterID"],
        form_data["adoptionDate"],
        form_data["dogID"],
    )

    foster_query = """
        UPDATE FosterDogs
        SET endDate = %s,
        reasonEnded = %s
        WHERE dogID = %s AND endDate IS NULL;
        """

    foster_values = (
        form_data["adoptionDate"],
        "Dog was adopted.",
        form_data["dogID"],
    )

    try:
        cursor.execute(query, adoption_values)

        # Stop early if dog is currently adopted
        if cursor.rowcount == 0:
            conn.rollback()
            return None

        adoption_id = cursor.lastrowid

        # End any active foster assignments
        cursor.execute(foster_query, foster_values)

        conn.commit()

        return adoption_id

    except Error:
        conn.rollback()
        return None

    finally:
        cursor.close()
        conn.close()

def delete_adoption(adoption_id: int) -> int:
    conn = get_db_conn()

    if not conn:
        return 0

    cursor = conn.cursor()

    try:
        result = cursor.callproc(
            "sp_adoption_delete",
            (adoption_id, 0),
        )

        return result[-1]

    except Error:
        return 0

    finally:
        cursor.close()
        conn.close()