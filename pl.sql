-- @@@@@@@ Stored Procedures for the Willamette Valley Dog Rescue DB @@@@@@@@@@
--
-- Authors:         Richard Larson & Alec Moschetti
-- Group:           7
-- Course:          CS 340 Summer 2026
-- Date Modified:   Wednesday August 5th, 2026
-- Description:     This file defines stored procedures for all the CUD
--                  features of the DB.
--                  It is a work-in-progress for converting all of our existing
--                  CUD functionality into stored procedures.
--                  Currently only Breeds CUD is in stored procedures.
-- Sources:
--  [1] https://canvas.oregonstate.edu/courses/2051721/pages/exploration-pl-slash-sql-quick-start-guide?module_item_id=26923360
--  [2] https://dev.mysql.com/doc/refman/26.7/en/information-functions.html
-- @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- All syntax on stored procedures was adapted from the Canvas module exploration [1]

-- @@@@@@@@@@@@@@@@@@@@@@@@@@@ BREEDS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

-- The following use of LAST_INSERT_ID() MySQL function was adapted from Canvas [1]

DROP PROCEDURE IF EXISTS sp_breed_create;
DELIMITER //
CREATE PROCEDURE sp_breed_create(IN breed_name VARCHAR(50), OUT breed_id INT)
BEGIN
    INSERT INTO Breeds (breedName) VALUES (breed_name);
    SET breed_id = LAST_INSERT_ID();
END //
DELIMITER ;

-- The update procedure finishes with a SELECT statement
-- to return the updated breed to the calling data layer.
DROP PROCEDURE IF EXISTS sp_breed_update;
DELIMITER //
CREATE PROCEDURE sp_breed_update(IN breed_name VARCHAR(50), IN breed_id INT)
BEGIN
    UPDATE Breeds
    SET breedName = breed_name
    WHERE breedID = breed_id;

    SELECT * FROM Breeds WHERE breedID = breed_id;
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
CREATE PROCEDURE sp_breed_delete(IN breed_id INT)
BEGIN
    DELETE FROM Breeds WHERE breedID = breed_id;

    SELECT ROW_COUNT();
END //
DELIMITER ;

-- @@@@@@@@@@@@@@@@@@@@@@@@@ END BREEDS CUD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
