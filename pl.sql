-- @@@@@@@ Stored Procedures for the Willamette Valley Dog Rescue DB @@@@@@@@@@
--
-- Authors:         Richard Larson & Alec Moschetti
-- Group:           7
-- Course:          CS 340 Summer 2026
-- Date Modified:   Sunday August 9th, 2026
-- Description:     This file defines stored procedures for all the CUD
--                  and RESET DB features.
--
-- Sources:
--  [1] https://canvas.oregonstate.edu/courses/2051721/pages/exploration-pl-slash-sql-quick-start-guide?module_item_id=26923360
--  [2] https://dev.mysql.com/doc/refman/26.7/en/information-functions.html
--  [3] https://www.mysqltutorial.org/mysql-basics/
--
-- AI Use:
-- Stored procedures were authored by the project team.
-- ChatGPT was used as a review tool to check completed procedures
-- for syntax errors, typos, inconsistencies, and alignment with the
-- Final Project rubric.

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- All syntax on stored procedures was adapted from the Canvas module exploration [1]

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ RESET DB @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Adapted the basic stored procedure syntax from the quick start module on Canvas [1]
DROP PROCEDURE IF EXISTS sp_reset;

DELIMITER //

CREATE PROCEDURE sp_reset()
BEGIN
    -- Disabled per peer feedback
    SET FOREIGN_KEY_CHECKS = 0;

    -- Reset database block.
    -- Important to drop tables in reverse dependency order for successful reset.

    -- Remove legacy table name if present to support reset on older database versions.
    DROP TABLE IF EXISTS FosterDogs; -- Old name for Fostered

    DROP TABLE IF EXISTS Fostered; -- M:M junction table
    DROP TABLE IF EXISTS Adoptions; -- M:M junction table
    DROP TABLE IF EXISTS Dogs;
    DROP TABLE IF EXISTS Adopters;
    DROP TABLE IF EXISTS Fosters;
    DROP TABLE IF EXISTS People;
    DROP TABLE IF EXISTS Breeds;

    -- @@@@@@@@@@@@@@@@@@@@ No FK dependencies @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    CREATE TABLE Breeds (
        breedID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        breedName VARCHAR(50) NOT NULL UNIQUE
    );

    CREATE TABLE People (
        personID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        firstName VARCHAR(255) NOT NULL,
        lastName VARCHAR(255) NOT NULL,
        phone VARCHAR(20),
        email VARCHAR(200),
        address VARCHAR(255) NOT NULL,
        city VARCHAR(60) NOT NULL,
        stateChars CHAR(2) NOT NULL,
        zip VARCHAR(10) NOT NULL,
        notes TEXT,
        dateCreated DATE NOT NULL
    );

-- @@@@@@@@@@@@@@@@@@@@ END No FK dependencies @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@ Has FK dependencies  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

    -- isActive DEFAULT value for Fosters tables
    -- adapted from source [3] mysqltutorial.org
    CREATE TABLE Fosters (
        fosterID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        personID INT UNSIGNED NOT NULL UNIQUE,
        isActive TINYINT NOT NULL DEFAULT 1,
        dogSizePreference ENUM(
            'Any', 'Small', 'Medium', 'Large'
        ) NOT NULL DEFAULT 'Any',
        registrationDate DATE NOT NULL,

        FOREIGN KEY (personID)
        REFERENCES People (personID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    );

    CREATE TABLE Adopters (
        adopterID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        personID INT UNSIGNED NOT NULL UNIQUE,
        dogSizePreference ENUM(
            'Any', 'Small', 'Medium', 'Large'
        ) NOT NULL DEFAULT 'Any',
        registrationDate DATE NOT NULL,

        FOREIGN KEY (personID)
        REFERENCES People (personID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    );

    CREATE TABLE Dogs (
        dogID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        dateOfBirth DATE NOT NULL,
        dogName VARCHAR(255) NOT NULL,
        gender ENUM('Male', 'Female', 'Unknown') NOT NULL,
        primaryBreedID INT UNSIGNED NOT NULL,
        secondaryBreedID INT UNSIGNED,

        FOREIGN KEY (primaryBreedID)
        REFERENCES Breeds (breedID)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

        FOREIGN KEY (secondaryBreedID)
        REFERENCES Breeds (breedID)
        ON DELETE SET NULL
        ON UPDATE CASCADE
    );

    -- @@@@@@@@@@@@@@@@@@@@ M:M Junction Tables @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

    CREATE TABLE Adoptions (
        adoptionID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        adoptionDate DATE NOT NULL,
        returnDate DATE,
        returnReason TEXT,
        dogID INT UNSIGNED NOT NULL,
        adopterID INT UNSIGNED NOT NULL,

        FOREIGN KEY (dogID)
        REFERENCES Dogs (dogID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

        FOREIGN KEY (adopterID)
        REFERENCES Adopters (adopterID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    );

    CREATE TABLE Fostered (
        fosteredID INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
        dogID INT UNSIGNED NOT NULL,
        fosterID INT UNSIGNED NOT NULL,
        startDate DATE NOT NULL,
        endDate DATE,
        reasonEnded VARCHAR(255),

        FOREIGN KEY (dogID)
        REFERENCES Dogs (dogID)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

        FOREIGN KEY (fosterID)
        REFERENCES Fosters (fosterID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
    );

    -- @@@@@@@@@@@@@@@@@@@@ END M:M Junction Tables @@@@@@@@@@@@@@@@@@@@@@@@@@@
    -- @@@@@@@@@@@@@@@@@@@@ END Has FK dependencies  @@@@@@@@@@@@@@@@@@@@@@@@@@

    SET FOREIGN_KEY_CHECKS = 1;

    -- @@@@@@@@@@@@@@@@@@@@ INSERT sample data here @@@@@@@@@@@@@@@@@@@@@@@@@@@

    INSERT INTO Breeds (breedName)
    VALUES
    ('French Bulldog'),
    ('Labrador Retriever'),
    ('Golden Retriever'),
    ('German Shepherd'),
    ('Dachshund');

    -- People for the dataset were generated with https://www.mockaroo.com
    -- We needed ~10 people to add people to both fosters and adopters
    INSERT INTO People (
        firstName,
        lastName,
        phone,
        email,
        address,
        city,
        stateChars,
        zip,
        dateCreated
    )
    VALUES
    (
        'Judie', 'Benettolo', '971-262-4839', 'jbenettolo0@cmu.edu',
        '5 Sauthoff Circle', 'Portland', 'OR', '97201', '2026-03-03'
    ),
    (
        'Maury', 'Endecott', '503-961-0417', 'mendecott1@wikipedia.org',
        '47743 Forest Lane', 'Salem', 'OR', '97306', '2025-12-20'
    ),
    (
        'Lisette', 'Petrakov', '971-918-3008', 'lpetrakov2@microsoft.com',
        '412 Thackeray Circle', 'Portland', 'OR', '97240', '2025-10-31'
    ),
    (
        'Julian', 'Jurkiewicz', '503-686-8145', 'jjurkiewicz3@google.cn',
        '171 Forster Drive', 'Portland', 'OR', '97221', '2025-12-29'
    ),
    (
        'Norah', 'Piesold', '503-167-9543', 'npiesold4@list-manage.com',
        '5 Heffernan Trail', 'Eugene', 'OR', '97405', '2025-12-10'
    ),
    (
        'Myles', 'Portlock', NULL, 'mportlock5@tamu.edu',
        '2 Fremont Trail', 'Portland', 'OR', '97229', '2025-11-26'
    ),
    (
        'Giordano', 'Roubay', '503-598-7576', 'groubay6@123-reg.co.uk',
        '524 Grim Lane', 'Portland', 'OR', '97286', '2025-12-20'
    ),
    (
        'Garold', 'McGeaney', '971-160-9786', 'gmcgeaney7@japanpost.jp',
        '72798 Buena Vista Drive', 'Salem', 'OR', '97312', '2026-03-16'
    ),
    (
        'Angelle', 'Brayley', '971-681-3378', 'abrayley8@usda.gov',
        '4 Stoughton Circle', 'Portland', 'OR', '97229', '2025-12-01'
    ),
    (
        'Moe', 'Greenstead', '503-298-9438', NULL,
        '18809 Superior Drive', 'Portland', 'OR', '97211', '2025-09-03'
    );

    INSERT INTO Fosters (
        personID,
        isActive,
        dogSizePreference,
        registrationDate
    )
    VALUES
    (2, 1, 'Small', '2025-12-20'),
    (4, 0, 'Large', '2025-12-29'),
    (5, 1, 'Any', '2025-12-10'),
    (7, 1, 'Medium', '2025-12-20'),
    (9, 1, 'Small', '2025-12-01');

    INSERT INTO Adopters (
        personID,
        dogSizePreference,
        registrationDate
    )
    VALUES
    (1, 'Large', '2026-03-03'),
    (3, 'Medium', '2025-10-31'),
    (4, 'Any', '2025-12-29'),
    (8, 'Small', '2026-03-16'),
    (9, 'Any', '2025-12-01');

    INSERT INTO Dogs (
        dateOfBirth,
        dogName,
        gender,
        primaryBreedID,
        secondaryBreedID
    )
    VALUES
    ('2022-04-12', 'Archie', 'Male', 1, NULL),
    ('2021-08-19', 'Bella', 'Female', 2, 3),
    ('2023-01-30', 'Cooper', 'Male', 3, NULL),
    ('2020-11-06', 'Daisy', 'Female', 4, 2),
    ('2024-02-14', 'Frankie', 'Unknown', 5, NULL);

    INSERT INTO Fostered (
        dogID,
        fosterID,
        startDate,
        endDate,
        reasonEnded
    )
    VALUES
    (1, 3, '2026-03-10', '2026-05-15', 'Dog was adopted.'),
    (2, 1, '2026-01-05', '2026-04-22', 'Dog was adopted.'),
    (3, 5, '2026-02-12', '2026-05-25', NULL),
    (4, 2, '2026-01-20', '2026-03-18', 'Dog was adopted.'),
    (5, 4, '2026-04-03', '2026-06-20', 'Dog was adopted.');

    INSERT INTO Adoptions (
        dogID,
        adopterID,
        adoptionDate,
        returnDate,
        returnReason
    )
    VALUES
    (1, 4, '2026-05-15', NULL, NULL),
    (2, 2, '2026-04-22', NULL, NULL),
    (3, 5, '2026-06-01', NULL, NULL),
    (
        4, 1, '2026-03-18', '2026-04-02',
        'The adopter''s life situation changed.'
    ),
    (5, 3, '2026-06-20', NULL, NULL);

-- @@@@@@@@@@@@@@@@@@@@ END INSERT sample data @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
END //

DELIMITER ;

CALL sp_reset();

-- @@@@@@@@@@@@@@@@@@@@@@@@@ END RESET DB @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@ DOGS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- The following use of LAST_INSERT_ID() MySQL function was adapted from Canvas [1]
DROP PROCEDURE IF EXISTS sp_dog_create;

DELIMITER //

CREATE PROCEDURE sp_dog_create (
    IN inDogName VARCHAR(255),
    IN inGender ENUM('Male', 'Female', 'Unknown'),
    IN inDateOfBirth DATE,
    IN inPrimaryBreedID INT,
    IN inSecondaryBreedID INT,
    OUT outDogID INT
)
BEGIN
    INSERT INTO Dogs (
        dogName,
        gender,
        dateOfBirth,
        primaryBreedID,
        secondaryBreedID 
    ) 
    VALUES (
        inDogName,
        inGender,
        inDateOfBirth,
        inPrimaryBreedID,
        inSecondaryBreedID
    );
    SET outDogID = LAST_INSERT_ID();

END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_dog_update;

DELIMITER //

CREATE PROCEDURE sp_dog_update (
    IN inDogName VARCHAR(255),
    IN inGender ENUM('Male', 'Female', 'Unknown'),
    IN inDateOfBirth DATE,
    IN inPrimaryBreedID INT,
    IN inSecondaryBreedID INT,
    IN inDogID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE Dogs SET 
        dogName = inDogName,
        gender = inGender,
        dateOfBirth = inDateOfBirth,
        primaryBreedID = inPrimaryBreedID,
        secondaryBreedID = inSecondaryBreedID 
    WHERE dogID = inDogID;

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_dog_delete;

DELIMITER //

CREATE PROCEDURE sp_dog_delete ( IN inDogID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Dogs
    WHERE dogID = inDogID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;
-- @@@@@@@@@@@@@@@@@@@@@@@@@ END DOGS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ BREEDS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

DROP PROCEDURE IF EXISTS sp_breed_create;

DELIMITER //

CREATE PROCEDURE sp_breed_create( 
    IN inBreedName VARCHAR(50),
    OUT outBreedID INT )
BEGIN
    INSERT INTO Breeds (breedName) VALUES (inBreedName);
    SET outBreedID = LAST_INSERT_ID();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_breed_update;

DELIMITER //

CREATE PROCEDURE sp_breed_update(
    IN inBreedName VARCHAR(50), 
    IN inBreedID INT,
    OUT outRowsUpdated INT )
BEGIN
    UPDATE Breeds
    SET breedName = inBreedName
    WHERE breedID = inBreedID;

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

-- The following procedure uses the ROW_COUNT() MySQL function.
-- Similar to the LAST_INSERT_ID() above, it's a built-in that
-- returns the number of rows affected by the DML statement.
-- Learned about its existence and use from the MySQL docs [2]
-- and adapted it for this procedure.
-- Date accessed: Wednesday August 5th, 2026
DROP PROCEDURE IF EXISTS sp_breed_delete;

DELIMITER //

CREATE PROCEDURE sp_breed_delete( IN inBreedID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Breeds WHERE breedID = inBreedID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;

-- @@@@@@@@@@@@@@@@@@@@@@@@@ END BREEDS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ PEOPLE CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

DROP PROCEDURE IF EXISTS sp_person_create;

DELIMITER //

CREATE PROCEDURE sp_person_create (
    IN inFirstName VARCHAR(255),
    IN inLastName VARCHAR(255),
    IN inPhone VARCHAR(20),
    IN inEmail VARCHAR(200),
    IN inAddress VARCHAR(255),
    IN inCity VARCHAR(60),
    IN inStateChars CHAR(2),
    IN inZip VARCHAR(10),
    IN inNotes TEXT,
    IN inDateCreated DATE,
    OUT outPersonID INT
)
BEGIN
    INSERT INTO People (
        firstName,
        lastName,
        phone,
        email,
        address,
        city,
        stateChars,
        zip,
        notes,
        dateCreated
    ) 
    VALUES (
        inFirstName,
        inLastName,
        inPhone,
        inEmail,
        inAddress,
        inCity,
        inStateChars,
        inZip,
        inNotes,
        inDateCreated
    );
    SET outPersonID = LAST_INSERT_ID();

END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_person_update;

DELIMITER //

CREATE PROCEDURE sp_person_update (
    IN inFirstName VARCHAR(255),
    IN inLastName VARCHAR(255),
    IN inPhone VARCHAR(20),
    IN inEmail VARCHAR(200),
    IN inAddress VARCHAR(255),
    IN inCity VARCHAR(60),
    IN inStateChars CHAR(2),
    IN inZip VARCHAR(10),
    IN inNotes TEXT,
    IN inPersonID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE People SET 
        firstName = inFirstName,
        lastName = inLastName,
        phone = inPhone,
        email = inEmail,
        address = inAddress,
        city = inCity,
        stateChars = inStateChars,
        zip = inZip,
        notes = inNotes
    WHERE personID = inPersonID;

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_person_delete;

DELIMITER //

CREATE PROCEDURE sp_person_delete ( IN inPersonID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM People
    WHERE personID = inPersonID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;
-- @@@@@@@@@@@@@@@@@@@@@@@@@ END PEOPLE CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ FOSTERS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

DROP PROCEDURE IF EXISTS sp_foster_create;

DELIMITER //

CREATE PROCEDURE sp_foster_create (
    IN inPersonID INT,
    IN inIsActive TINYINT,
    IN inDogSizePreference ENUM('Any', 'Small', 'Medium', 'Large'),
    IN inRegistrationDate DATE,
    OUT outFosterID INT
)
BEGIN
    INSERT INTO Fosters (
        personID,
        isActive,
        dogSizePreference,
        registrationDate
    ) 
    VALUES (
        inPersonID,
        inIsActive,
        inDogSizePreference,
        inRegistrationDate
    );
    SET outFosterID = LAST_INSERT_ID();

END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_foster_update;

DELIMITER //

CREATE PROCEDURE sp_foster_update (
    IN inIsActive TINYINT,
    IN inDogSizePreference ENUM('Any', 'Small', 'Medium', 'Large'),
    IN inRegistrationDate DATE,
    IN inFosterID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE Fosters SET 
        isActive = inIsActive,
        dogSizePreference = inDogSizePreference,
        registrationDate = inRegistrationDate
    WHERE fosterID = inFosterID;

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_foster_delete;

DELIMITER //

CREATE PROCEDURE sp_foster_delete ( IN inFosterID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Fosters
    WHERE fosterID = inFosterID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;
-- @@@@@@@@@@@@@@@@@@@@@@@@@ END FOSTERS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ ADOPTERS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

DROP PROCEDURE IF EXISTS sp_adopter_create;

DELIMITER //

CREATE PROCEDURE sp_adopter_create (
    IN inPersonID INT,
    IN inDogSizePreference ENUM('Any', 'Small', 'Medium', 'Large'),
    IN inRegistrationDate DATE,
    OUT outAdopterID INT
)
BEGIN
    INSERT INTO Adopters (
        personID,
        dogSizePreference,
        registrationDate
    ) 
    VALUES (
        inPersonID,
        inDogSizePreference,
        inRegistrationDate
    );
    SET outAdopterID = LAST_INSERT_ID();

END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_adopter_update;

DELIMITER //

CREATE PROCEDURE sp_adopter_update (
    IN inDogSizePreference ENUM('Any', 'Small', 'Medium', 'Large'),
    IN inRegistrationDate DATE,
    IN inAdopterID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE Adopters SET 
        dogSizePreference = inDogSizePreference,
        registrationDate = inRegistrationDate
    WHERE adopterID = inAdopterID;

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_adopter_delete;

DELIMITER //

CREATE PROCEDURE sp_adopter_delete ( 
    IN inAdopterID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Adopters
    WHERE adopterID = inAdopterID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;

-- @@@@@@@@@@@@@@@@@@@@@@@@@ END ADOPTERS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ FOSTERED CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Creates a Fostered relationship only if the dog is not currently
-- in another active foster placement or adoption.
DROP PROCEDURE IF EXISTS sp_fostered_create;

DELIMITER //

CREATE PROCEDURE sp_fostered_create (
    IN inFosterID INT,
    IN inDogID INT,
    IN inStartDate DATE,
    OUT outFosteredID INT
)
BEGIN
    INSERT INTO Fostered (
        fosterID,
        dogID,
        startDate
    ) 
    SELECT
        inFosterID,
        inDogID,
        inStartDate
    WHERE NOT EXISTS (
        SELECT 1 FROM Fostered
        WHERE dogID = inDogID AND endDate IS NULL
    )
    AND NOT EXISTS (
        SELECT 1 FROM Adoptions
        WHERE dogID = inDogID AND returnDate IS NULL
    );
    IF ROW_COUNT() > 0 THEN
        SET outFosteredID = LAST_INSERT_ID();
    ELSE
        SET outFosteredID = NULL;
    END IF;

END //

DELIMITER ;

-- Updates a Fostered relationship. If the placement remains active,
-- prevents the dog from also having another active foster placement
-- or active adoption.
DROP PROCEDURE IF EXISTS sp_fostered_update;

DELIMITER //

CREATE PROCEDURE sp_fostered_update (
    IN inFosterID INT,
    IN inDogID INT,
    IN inStartDate DATE,
    IN inEndDate DATE,
    IN inReasonEnded VARCHAR(255),
    IN inFosteredID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE Fostered SET
        fosterID = inFosterID,
        dogID = inDogID,
        startDate = inStartDate,
        endDate = inEndDate,
        reasonEnded = inReasonEnded
    WHERE fosteredID = inFosteredID
    AND (
        inEndDate IS NOT NULL
        OR (
            NOT EXISTS (
                SELECT 1 FROM Fostered WHERE dogID = inDogID
                AND endDate IS NULL AND fosteredID <> inFosteredID
            )
            AND NOT EXISTS (
                SELECT 1 FROM Adoptions WHERE dogID = inDogID
                AND returnDate IS NULL
            )
        )
    );

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_fostered_delete;

DELIMITER //

CREATE PROCEDURE sp_fostered_delete ( 
    IN inFosteredID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Fostered
    WHERE fosteredID = inFosteredID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;

-- @@@@@@@@@@@@@@@@@@@@@@@@@ END FOSTERED CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- @@@@@@@@@@@@@@@@@@@@@@@@@@ ADOPTIONS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Creates an Adoption only if the dog has no active adoption.
-- On success, also ends any active foster placement for that dog.
-- A transaction keeps the related database changes together.
DROP PROCEDURE IF EXISTS sp_adoption_create;

DELIMITER //

CREATE PROCEDURE sp_adoption_create (
    IN inDogID INT,
    IN inAdopterID INT,
    IN inAdoptionDate DATE,
    OUT outAdoptionID INT
)
BEGIN
    DECLARE rows_created INT;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET outAdoptionID = NULL;
    END;

    START TRANSACTION;

    INSERT INTO Adoptions (
        dogID,
        adopterID,
        adoptionDate
    )
    SELECT
        inDogID,
        inAdopterID,
        inAdoptionDate
    WHERE NOT EXISTS (
        SELECT 1
        FROM Adoptions
        WHERE dogID = inDogID
        AND returnDate IS NULL
    );

    -- Make sure we successfully created a record before updating Fostered
    SET rows_created = ROW_COUNT();
    IF rows_created > 0 THEN
        SET outAdoptionID = LAST_INSERT_ID();

        UPDATE Fostered
        SET
            endDate = inAdoptionDate,
            reasonEnded = 'Dog was adopted.'
        WHERE dogID = inDogID
        AND endDate IS NULL;

        COMMIT;
    ELSE
        ROLLBACK;
        SET outAdoptionID = NULL;

    END IF;
END //

DELIMITER ;

-- Updates an Adoption. If the adoption remains active, prevents the dog
-- from simultaneously having another active adoption or foster placement.
DROP PROCEDURE IF EXISTS sp_adoption_update;

DELIMITER //

CREATE PROCEDURE sp_adoption_update (
    IN inDogID INT,
    IN inAdopterID INT,
    IN inAdoptionDate DATE,
    IN inReturnDate DATE,
    IN inReturnReason TEXT,
    IN inAdoptionID INT,
    OUT outRowsUpdated INT
)
BEGIN
    UPDATE Adoptions SET
        dogID = inDogID,
        adopterID = inAdopterID,
        adoptionDate = inAdoptionDate,
        returnDate = inReturnDate,
        returnReason = inReturnReason
    WHERE adoptionID = inAdoptionID
    AND (
        inReturnDate IS NOT NULL
        OR (
            NOT EXISTS (
                SELECT 1 FROM Adoptions WHERE dogID = inDogID
                AND returnDate IS NULL AND adoptionID <> inAdoptionID
            )
            AND NOT EXISTS (
                SELECT 1 FROM Fostered WHERE dogID = inDogID
                AND endDate IS NULL
            )
        )
    );

    SET outRowsUpdated = ROW_COUNT();
END //

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_adoption_delete;

DELIMITER //

CREATE PROCEDURE sp_adoption_delete ( 
    IN inAdoptionID INT, OUT outRowsDeleted INT )
BEGIN
    DELETE FROM Adoptions
    WHERE adoptionID = inAdoptionID;

    SET outRowsDeleted = ROW_COUNT();
END //

DELIMITER ;

-- @@@@@@@@@@@@@@@@@@@@@@@@ END ADOPTIONS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@