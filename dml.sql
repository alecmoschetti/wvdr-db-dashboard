/* @@@@@@@@@ DML for the Willamette Valey Dog Rescue Database project @@@@@@@@@@
-- Authors:     Richard Larson & Alec Moschetti
-- Group:       7
-- Course:      CS 340 Summer 2026
-- Date:        Wednesday July 29th, 2026
-- Description:
--              DML for all DB CRUD queries,
--              any variable preceded by an @ will be acquired from the backend.
-- Sources:
--  [1] https://mysqltutorial.org/mysql-string-functions/mysql-concat/
--  [2] https://www.mysqltutorial.org/mysql-basics/mysql-exists/
-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ */

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ DOGS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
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

-- Update the breedName for an already created Dog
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
    stateChars, zip, notes
)
VALUES (
    @firstName, @lastName, @phone, @email, @address, @city,
    @stateChars, @zip, @notes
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
    People.lastName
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

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ FOSTERDOGS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Create a new FosterDog entry. Assigns a dog to a foster home, but only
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

-- Retrieves data for a single FosterDog entry. Used to populate information
-- for the edit and return dog fields.
SELECT
    Fostered.fosteredID,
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

-- Updates a FosterDog entry. This is not used to facilitate a dog being 
-- returned; only modifies existing entries. The front end prevents
-- endDate and reasonEnded being modified if the dog is not returned/adopted.
UPDATE Fostered SET
    startDate = @startDate,
    endDate = @endDate,
    reasonEnded = @reasonEnded
WHERE fosteredID = @fosteredID;

-- This is called when a fostered dog is returned. 
UPDATE Fostered SET
    endDate = @endDate,
    reasonEnded = @reasonEnded
WHERE fosteredID = @fosteredID;

-- Creates a new Adoption record. There is a safety check to ensure that
-- dog has not already been given out for adoption. First of two queries.
-- Adapted this query with the NOT EXISTS operator from mysqltutorial page [2]
INSERT INTO Adoptions (dogID, adopterID, adoptionDate)
SELECT
    @dogID,
    @adopterID,
    @adoptionDate
WHERE NOT EXISTS (
    SELECT 1 FROM Adoptions
    WHERE dogID = @dogID AND returnDate IS NULL
);

-- The second query to facilitate creating a new adoption record. This checks
-- if the dog to be adopted is currently in a foster home, and returns it
-- accordingly. reasonEnded is hard coded to "Dog was adopted."
UPDATE Fostered
SET endDate = @endDate, reasonEnded = 'Dog was adopted.'
WHERE dogID = @dogID AND endDate IS NULL;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END FOSTERDOGS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ ADOPTIONS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Retrieves all adoption records. Used on the main Adoptions page.
SELECT
    Adoptions.adoptionID,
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
    ON Adopters.personId = People.personID
JOIN Dogs
    ON Adoptions.dogID = Dogs.dogID
JOIN Breeds AS PrimaryBreed
    ON Dogs.primaryBreedID = PrimaryBreed.breedID
LEFT JOIN Breeds AS SecondaryBreed
    ON Dogs.secondaryBreedID = SecondaryBreed.breedID;

-- Retrives a single adoption record. Used for the edit and return features.
SELECT
    Adoptions.adoptionID,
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
    ON Adopters.personId = People.personID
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

-- Used to update an existing Adoption transaction. This is not used to return
-- a dog from adoption. Like Fostered, there is front end protection
-- to prevent returnDate and returnReason being edited if the dog has not
-- been returned.
UPDATE Adoptions SET
    adoptionDate = @adoptionDate,
    returnDate = @returnDate,
    returnReason = @returnReason
WHERE adoptionID = @adoptionID;

-- Used for returning an adopted dog, so only the return fields can be
-- modified.
UPDATE Adoptions SET
    returnDate = @returnDate,
    returnReason = @returnReason
WHERE adoptionID = @adoptionID;

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ END ADOPTIONS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
