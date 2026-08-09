/* @@@@@@@@@ DML for the Willamette Valley Dog Rescue Database project @@@@@@@@
-- Authors:     Richard Larson & Alec Moschetti
-- Group:       7
-- Course:      CS 340 Summer 2026
-- Date:        Sunday August 9th, 2026
-- Description:
--              DML for all DB CRUD queries,
--              any variable preceded by @ will be acquired from the backend.
-- Sources:
--  [1] https://mysqltutorial.org/mysql-string-functions/mysql-concat/
--  [2] https://www.mysqltutorial.org/mysql-basics/mysql-exists/
-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ */

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ DOGS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
-- Get all dogs for the Dogs page, which displays information of each dog
-- Joins with the Breeds lookup table to convert BreedIds to breedNames.

SELECT
    dogID,
    dogName,
    gender,
    dateOfBirth,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed
FROM Dogs
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID;

-- Fetch a single dog's data, used for populating the edit dog page.
SELECT
    dogID,
    dogName,
    gender,
    dateOfBirth,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed
FROM Dogs
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID
WHERE dogID = @dogID;

-- Add a new dog
INSERT INTO Dogs (
    dogName, gender, dateOfBirth, primaryBreedID,
    secondaryBreedID
)
VALUES (
    @dogName, @gender, @dateOfBirth, @primaryBreedID,
    @secondaryBreedID
);

-- Update a dog's data, based on the Update Dog submission
UPDATE Dogs SET
    dogName = @dogName,
    gender = @gender,
    dateOfBirth = @dateOfBirth,
    primaryBreedID = @primaryBreedID,
    secondaryBreedID = @secondaryBreedID
WHERE dogID = @dogID;

-- Delete a dog's data
DELETE FROM Dogs
WHERE dogID = @dogID;
-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END DOGS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ BREEDS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create a new dog breed
INSERT INTO Breeds (breedName) VALUES (@breedName);

-- Retrieve all breedIDs and breedNames for the main Dog Breeds page, sorts 
-- them in alphabetical order.
SELECT
    breedID,
    breedName
FROM Breeds
ORDER BY breedName ASC;

-- Retrieve the information for one dog breed.
SELECT
    breedID,
    breedName
FROM Breeds
WHERE breedID = @breedID;

-- Update the breedName for an already created Breed
UPDATE Breeds SET breedName = @breedName
WHERE breedID = @breedID;

-- Delete a Breed from the lookup table
DELETE FROM Breeds
WHERE breedID = @breedID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END BREEDS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ PEOPLE @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create a new Person
INSERT INTO People (
    firstName, lastName, phone, email, address, city,
    stateChars, zip, notes, dateCreated
)
VALUES (
    @firstName, @lastName, @phone, @email, @address, @city,
    @stateChars, @zip, @notes, @dateCreated
);

-- Retrieve information for one person
SELECT
    personID,
    firstName,
    lastName,
    phone,
    email,
    address,
    city,
    stateChars,
    zip,
    notes
FROM People
WHERE personID = @personID;

-- Retrieve information for all people. If a person is found
-- in either the Adopters or Foster tables, sets the corresponding variable
-- to TRUE.
-- Adapted this query with the EXISTS operator from the mysqltutorial page [2]
SELECT
    personID,
    firstName,
    lastName,
    phone,
    email,
    address,
    city,
    stateChars,
    zip,
    notes,
    EXISTS(
        SELECT 1 FROM Adopters
        WHERE Adopters.personID = People.personID)
        AS isAdopter,
    EXISTS(
        SELECT 1 FROM Fosters
        WHERE Fosters.personID = People.personID)
        AS isFoster,
    dateCreated
FROM People;

-- Update a person's information
UPDATE People SET
    firstName = @firstName, lastName = @lastName, phone = @phone,
    email = @email, address = @address, city = @city, stateChars = @stateChars,
    zip = @zip, notes = @notes
WHERE personID = @personID;

-- Delete a person
DELETE FROM People
WHERE personID = @personID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END PEOPLE @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ FOSTERS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create a new Foster (add a new foster home)
INSERT INTO Fosters (personID, isActive, dogSizePreference, registrationDate)
VALUES (@personID, @isActive, @dogSizePreference, @registrationDate);

-- Retrieve the information for a single foster home. Joins with the People
-- table to also include the foster parent's full name.
SELECT
    fosterID,
    Fosters.personID,
    isActive,
    dogSizePreference,
    registrationDate,
    People.firstName,
    People.lastName
FROM Fosters
JOIN People ON Fosters.personID = People.personID
WHERE fosterID = @fosterID;

-- Retrieves information for all current foster homes
SELECT
    fosterID,
    People.firstName,
    People.lastName,
    People.phone,
    People.email,
    People.address,
    People.city,
    People.stateChars,
    People.zip,
    isActive,
    dogSizePreference,
    registrationDate
FROM Fosters
JOIN People
    ON Fosters.personID = People.personID
ORDER BY People.lastName ASC;

-- Retrieves all People not currently registered as a Foster
-- Adapted the use of the NOT EXISTS operator from mysqltutorial page [2]
SELECT
    People.personID,
    People.firstName,
    People.lastName
FROM People
WHERE
    NOT EXISTS (
        SELECT 1
        FROM Fosters
        WHERE Fosters.personID = People.personID
    )
ORDER BY People.lastName ASC;

-- Update the data for a foster
UPDATE Fosters SET
    isActive = @isActive,
    dogSizePreference = @dogSizePreference,
    registrationDate = @registrationDate
WHERE fosterID = @fosterID;

-- Delete a foster
DELETE FROM Fosters
WHERE fosterID = @fosterID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END FOSTERS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ ADOPTERS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create an adopter
INSERT INTO Adopters (
    personID,
    dogSizePreference,
    registrationDate
)
VALUES (@personID, @dogSizePreference, @registrationDate);

-- Retrieve all registered adopters
SELECT
    adopterID,
    People.firstName,
    People.lastName,
    People.phone,
    People.email,
    People.address,
    People.city,
    People.stateChars,
    People.zip,
    dogSizePreference,
    registrationDate
FROM Adopters
JOIN People ON Adopters.personID = People.personID
ORDER BY People.lastName ASC;

-- Retrieve the data for a single adopter
SELECT
    adopterID,
    Adopters.personID,
    dogSizePreference,
    People.firstName,
    People.lastName,
    registrationDate
FROM Adopters
JOIN People
    ON Adopters.personID = People.personID
WHERE adopterID = @adopterID;

-- Retrieve all eligible adopters 
-- (i.e., people not already registered as an adopter).
-- Similar to retrieval of eligible fosters above.
-- Adapted the use of the NOT EXISTS operator from the mysqltutorial page [2]
SELECT
    People.personID,
    People.firstName,
    People.lastName
FROM People
WHERE
    NOT EXISTS (
        SELECT 1
        FROM
            Adopters
        WHERE
            Adopters.personID = People.personID
    )
ORDER BY People.lastName ASC;

-- Update an adopter
UPDATE Adopters SET
    dogSizePreference = @dogSizePreference,
    registrationDate = @registrationDate
WHERE adopterID = @adopterID;

-- Delete an adopter
DELETE FROM Adopters
WHERE adopterID = @adopterID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END ADOPTERS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ FOSTERED @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create a new Fostered entry. Assigns a dog to a foster home, but only
-- works if the dog is not currently fostered or adopted.
-- Adapted this query with the NOT EXISTS operator from mysqltutorial page [2]
INSERT INTO Fostered (fosterID, dogID, startDate)
SELECT
    @fosterID,
    @dogID,
    @startDate
WHERE NOT EXISTS (
    SELECT 1 FROM Fostered
    WHERE dogID = @dogID AND endDate IS NULL
)
AND NOT EXISTS (
    SELECT 1 FROM Adoptions
    WHERE dogID = @dogID AND returnDate IS NULL
);

-- Retrieves all records of when any dog was fostered. Several joins
-- are used to retrieve relevant information for both the Dog and the Foster.
-- Usage of CONCAT adapted from the mysqltutorial page [1]
SELECT
    Fostered.fosteredID,
    Fostered.fosterID,
    Fostered.dogID,
    CONCAT(People.firstName, ' ', People.lastName) AS fullName,
    People.phone,
    People.email,
    Dogs.dogName,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed,
    Fostered.startDate,
    Fostered.endDate,
    Fostered.reasonEnded
FROM Fostered
JOIN Fosters ON Fostered.fosterID = Fosters.fosterID
JOIN People ON Fosters.personID = People.personID
JOIN Dogs ON Fostered.dogID = Dogs.dogID
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID;

-- Retrieves data for a single Fostered entry. Used to populate information
-- for the edit and return dog fields.
SELECT
    Fostered.fosteredID,
    Fostered.fosterID,
    Fostered.dogID,
    CONCAT(People.firstName, ' ', People.lastName) AS fullName,
    People.phone,
    People.email,
    Dogs.dogName,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed,
    Fostered.startDate,
    Fostered.endDate,
    Fostered.reasonEnded
FROM Fostered
JOIN Fosters ON Fostered.fosterID = Fosters.fosterID
JOIN People ON Fosters.personID = People.personID
JOIN Dogs ON Fostered.dogID = Dogs.dogID
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID
WHERE Fostered.fosteredID = @fosteredID;

-- Updates a Fostered entry. Ensures no conflicts will occur by comparing 
-- against existing Fostered and Adoption records.
UPDATE Fostered SET
    fosterID = @fosterID,
    dogID = @dogID,
    startDate = @startDate,
    endDate = @endDate,
    reasonEnded = @reasonEnded
WHERE fosteredID = @fosteredID
AND (
    @endDate IS NOT NULL
    OR (
        NOT EXISTS (
            SELECT 1 FROM Fostered WHERE dogID = @dogID
            AND endDate IS NULL AND fosteredID <> @fosteredID
        )
        AND NOT EXISTS (
            SELECT 1 FROM Adoptions WHERE dogID = @dogID
            AND returnDate IS NULL
        )
    )
);

-- Delete a Fostered entry
DELETE FROM Fostered
WHERE fosteredID = @fosteredID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END FOSTERED @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ ADOPTIONS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- The two following queries are both involved with creating a new Adoption.
-- The first operation creates an Adoption record if the dog is not currently
-- adopted. If the Adoption is successfully created, then the second operation
-- checks for an active Fostered entry for the same dog. If found, it ends that
-- foster placement by setting endDate and reasonEnded.
INSERT INTO Adoptions (
            dogID,
            adopterID,
            adoptionDate
        )
        SELECT @dogID, @adopterID, @adoptionDate
        WHERE NOT EXISTS (
            SELECT 1
            FROM Adoptions
            WHERE dogID = @dogID AND returnDate IS NULL
            );

UPDATE Fostered
    SET endDate = @adoptionDate,
    reasonEnded = 'Dog was adopted.'
    WHERE dogID = @dogID AND endDate IS NULL;

-- Retrieves all adoption records. Used on the main Adoptions page.
SELECT
    Adoptions.adoptionID,
    Adoptions.adopterID,
    Adoptions.dogID,
    CONCAT(People.firstName, ' ', People.lastName) AS fullName,
    People.phone,
    People.email,
    Dogs.dogName,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed,
    Adoptions.adoptionDate,
    Adoptions.returnDate,
    Adoptions.returnReason
FROM Adoptions
JOIN Adopters
    ON Adoptions.adopterID = Adopters.adopterID
JOIN People
    ON Adopters.personID = People.personID
JOIN Dogs
    ON Adoptions.dogID = Dogs.dogID
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID;

-- Retrieves a single adoption record. Used for the edit and return features.
SELECT
    Adoptions.adoptionID,
    Adoptions.adopterID,
    Adoptions.dogID,
    CONCAT(People.firstName, ' ', People.lastName) AS fullName,
    People.phone,
    People.email,
    Dogs.dogName,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed,
    Adoptions.adoptionDate,
    Adoptions.returnDate,
    Adoptions.returnReason
FROM Adoptions
JOIN Adopters
    ON Adoptions.adopterID = Adopters.adopterID
JOIN People
    ON Adopters.personID = People.personID
JOIN Dogs
    ON Adoptions.dogID = Dogs.dogID
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID
WHERE Adoptions.adoptionID = @adoptionID;

-- Retrieves all dogs that are eligible for adoption. This is simply any
-- dog not currently adopted. Dogs in foster homes are eligible. Used to
-- populate the dropdown for creating a new adoption.
-- Adapted this query with the NOT EXISTS operator from mysqltutorial page [2]
SELECT
    Dogs.dogID,
    Dogs.dogName,
    PrimaryBreed.breedName AS primaryBreed,
    SecondaryBreed.breedName AS secondaryBreed,
    Dogs.dateOfBirth
FROM Dogs
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID
WHERE NOT EXISTS (
    SELECT 1
    FROM Adoptions
    WHERE
        Dogs.dogID = Adoptions.dogID
        AND Adoptions.returnDate IS NULL
);

-- Used to update an existing Adoption transaction. Checks against existing
-- Adoptions and Fostered records to ensure no errors.
UPDATE Adoptions SET
    dogID = @dogID,
    adopterID = @adopterID,
    adoptionDate = @adoptionDate,
    returnDate = @returnDate,
    returnReason = @returnReason
WHERE adoptionID = @adoptionID
AND (
        @returnDate IS NOT NULL
        OR (
            NOT EXISTS (
                SELECT 1 FROM Adoptions WHERE dogID = @dogID
                AND returnDate IS NULL AND adoptionID <> @adoptionID
            )
            AND NOT EXISTS (
                SELECT 1 FROM Fostered WHERE dogID = @dogID
                AND endDate IS NULL
            )
        )
);

-- Delete an Adoption entry
DELETE FROM Adoptions
WHERE adoptionID = @adoptionID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END ADOPTIONS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
