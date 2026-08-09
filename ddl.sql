-- @@@@@@@ RESET SP for the Willamette Valley Dog Rescue Database project @@@@@
--
-- Authors:         Richard Larson & Alec Moschetti
-- Group:           7
-- Course:          CS 340 Summer 2026
-- Date Modified:   Sunday August 9th, 2026
-- Description:     Data Definition Queries for the CS340 Portfolio Project.
--                  This file creates the database schema, inserts sample data,
--                  and defines the stored procedure used to reset the database.
-- Sources:
--  [1] https://devhints.io/mysql
--  [2] https://www.mysqltutorial.org/mysql-basics/mysql-default
--  [3] https://canvas.oregonstate.edu/courses/2051721/pages/exploration-pl-slash-sql-quick-start-guide?module_item_id=26923360
-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- Adapted the basic stored procedure syntax from the quick start module on Canvas [3]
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

    -- @@@@@@@@@@@@@@@@@@@@ No FK dependencies @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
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
    -- adapted from source [2] mysqltutorial.org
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

    -- @@@@@@@@@@@@@@@@@@@@ END M:M Junction Tables @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    -- @@@@@@@@@@@@@@@@@@@@ END Has FK dependencies  @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

    SET FOREIGN_KEY_CHECKS = 1;

    -- @@@@@@@@@@@@@@@@@@@@ INSERT sample data here @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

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