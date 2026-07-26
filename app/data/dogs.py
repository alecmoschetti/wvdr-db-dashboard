from app.data.db import get_db_conn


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
