USE discord;

DROP TABLE IF EXISTS UserNotesLog;
DROP TABLE IF EXISTS UserNotes;

DROP PROCEDURE IF EXISTS sp_insert_user_note;
DROP PROCEDURE IF EXISTS sp_link_user_role_by_names;
DROP PROCEDURE IF EXISTS sp_insert_nonames;
DROP PROCEDURE IF EXISTS sp_get_user_stats;
DROP PROCEDURE IF EXISTS sp_create_random_tables;
DROP PROCEDURE IF EXISTS sp_create_dynamic_tables_by_usernames;
DROP PROCEDURE IF EXISTS sp_create_dbs_by_roles;

DROP FUNCTION IF EXISTS fn_calculate_user_statistics;

DROP TRIGGER IF EXISTS trg_check_user_exists_usernotes;
DROP TRIGGER IF EXISTS trg_prevent_user_deletion;
DROP TRIGGER IF EXISTS trg_min_roles_count;
DROP TRIGGER IF EXISTS trg_log_usernote_deletion;
DROP TRIGGER IF EXISTS trg_username_format;
DROP TRIGGER IF EXISTS trg_note_format;
DROP TRIGGER IF EXISTS trg_users_username_whitelist;
DROP PROCEDURE IF EXISTS sp_insert_nonames;




CREATE TABLE UserNotes (
    note_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    note_text VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE UserNotesLog (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    note_id INT,
    user_id INT,
    deleted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


DELIMITER $$
CREATE TRIGGER trg_check_user_exists_usernotes
BEFORE INSERT ON UserNotes
FOR EACH ROW
BEGIN
    DECLARE user_exists INT;
    SELECT COUNT(*) INTO user_exists FROM Users WHERE id = NEW.user_id;

    IF user_exists = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'User does not exist!';
    END IF;
END$$
DELIMITER ;

DELIMITER $$
CREATE TRIGGER trg_prevent_user_deletion
BEFORE DELETE ON Users
FOR EACH ROW
BEGIN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'User deletion is forbidden.';
END$$
DELIMITER ;


DELIMITER $$
CREATE TRIGGER trg_min_roles_count
BEFORE DELETE ON Roles
FOR EACH ROW
BEGIN
    DECLARE cnt INT;
    SELECT COUNT(*) INTO cnt FROM Roles;

    IF cnt <= 6 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Minimum 6 roles must remain.';
    END IF;
END$$
DELIMITER ;


DELIMITER $$
CREATE TRIGGER trg_log_usernote_deletion
AFTER DELETE ON UserNotes
FOR EACH ROW
BEGIN
    INSERT INTO UserNotesLog (note_id, user_id)
    VALUES (OLD.note_id, OLD.user_id);
END$$
DELIMITER ;

DELIMITER $$
CREATE TRIGGER trg_username_format
BEFORE INSERT ON Users
FOR EACH ROW
BEGIN
    IF NEW.username NOT REGEXP '^[A-LN-QS-Z][A-LN-QS-Z]-[0-9]{3}-[0-9]{2}$' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Username format invalid.';
    END IF;
END$$
DELIMITER ;

DELIMITER $$
CREATE TRIGGER trg_note_format
BEFORE INSERT ON UserNotes
FOR EACH ROW
BEGIN
    IF NEW.note_text NOT REGEXP '^[AMZ][0-9]{5}[A-Za-z]{2}$' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Note text format invalid.';
    END IF;
END$$
DELIMITER ;


DELIMITER $$
CREATE TRIGGER trg_note_text_no_double_zero
BEFORE INSERT ON UserNotes
FOR EACH ROW
BEGIN
    IF RIGHT(NEW.note_text, 2) = '00' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Note text cannot end with two zeros.';
    END IF;
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_insert_user_note(
    IN p_user_id INT,
    IN p_note_text VARCHAR(255)
)
BEGIN
    INSERT INTO UserNotes (user_id, note_text)
    VALUES (p_user_id, p_note_text);
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_link_user_role_by_names(
    IN p_username VARCHAR(100),
    IN p_role_name VARCHAR(100)
)
BEGIN
    DECLARE v_user INT;
    DECLARE v_role INT;

    SELECT id INTO v_user FROM Users WHERE username = p_username;
    SELECT id INTO v_role FROM Roles WHERE name = p_role_name;

    IF v_user IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='User not found';
    END IF;

    IF v_role IS NULL THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='Role not found';
    END IF;

    INSERT INTO UserRoles(user_id, role_id) VALUES(v_user, v_role);
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_insert_nonames()
BEGIN
    DECLARE i INT DEFAULT 1;

    WHILE i <= 10 DO
        INSERT INTO Users(username, email, password)
        VALUES (
            CONCAT(
                'UU-',
                LPAD(FLOOR(RAND()*999), 3, '0'),
                '-',
                LPAD(FLOOR(RAND()*99), 2, '0')
            ),
            CONCAT('noname_', UUID(), '@example.com'),
            'hash'
        );

        SET i = i + 1;
    END WHILE;
END$$
DELIMITER ;



DELIMITER $$
CREATE FUNCTION fn_calculate_user_statistics(
    p_mode VARCHAR(10)
)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE res DECIMAL(10,2);

    IF p_mode='MAX' THEN
        SELECT MAX(id) INTO res FROM Users;
    ELSEIF p_mode='MIN' THEN
        SELECT MIN(id) INTO res FROM Users;
    ELSEIF p_mode='AVG' THEN
        SELECT AVG(id) INTO res FROM Users;
    ELSEIF p_mode='SUM' THEN
        SELECT SUM(id) INTO res FROM Users;
    ELSE
        SET res=0;
    END IF;

    RETURN res;
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_get_user_stats()
BEGIN
    SELECT
        fn_calculate_user_statistics('MAX') AS max_id,
        fn_calculate_user_statistics('MIN') AS min_id,
        fn_calculate_user_statistics('AVG') AS avg_id,
        fn_calculate_user_statistics('SUM') AS sum_id;
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_create_random_tables()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_id INT;
    DECLARE v_name VARCHAR(50);

    DECLARE t1 VARCHAR(100);
    DECLARE t2 VARCHAR(100);

    DECLARE cur CURSOR FOR SELECT id, username FROM Users;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    SET t1 = CONCAT('backup_users1_', DATE_FORMAT(NOW(), '%Y%m%d_%H%i%s'));
    SET t2 = CONCAT('backup_users2_', DATE_FORMAT(NOW(), '%Y%m%d_%H%i%s'));

    SET @c1 = CONCAT('CREATE TABLE ',t1,' LIKE Users');
    PREPARE s1 FROM @c1; EXECUTE s1; DEALLOCATE PREPARE s1;

    SET @c2 = CONCAT('CREATE TABLE ',t2,' LIKE Users');
    PREPARE s2 FROM @c2; EXECUTE s2; DEALLOCATE PREPARE s2;

    OPEN cur;
    loop_users: LOOP
        FETCH cur INTO v_id, v_name;
        IF done THEN LEAVE loop_users; END IF;

        IF RAND() < 0.5 THEN
            SET @i1 = CONCAT('INSERT INTO ',t1,' SELECT * FROM Users WHERE id=',v_id);
            PREPARE s FROM @i1; EXECUTE s; DEALLOCATE PREPARE s;
        ELSE
            SET @i2 = CONCAT('INSERT INTO ',t2,' SELECT * FROM Users WHERE id=',v_id);
            PREPARE s FROM @i2; EXECUTE s; DEALLOCATE PREPARE s;
        END IF;
    END LOOP;

    CLOSE cur;

    SELECT t1 AS table1, t2 AS table2;
END$$
DELIMITER ;


DELIMITER $$
CREATE PROCEDURE sp_create_dynamic_tables_by_usernames()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_name VARCHAR(50);
    DECLARE tbl VARCHAR(120);
    DECLARE col_count INT;
    DECLARE i INT;

    DECLARE cur CURSOR FOR SELECT username FROM Users;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    OPEN cur;
    loop_users: LOOP
        FETCH cur INTO v_name;
        IF done THEN LEAVE loop_users; END IF;

        SET tbl = CONCAT(v_name,'_',UNIX_TIMESTAMP());
        SET col_count = FLOOR(1 + RAND()*9);

        SET @sql = CONCAT('CREATE TABLE `',tbl,'` (id INT AUTO_INCREMENT PRIMARY KEY');
        SET i = 1;
        WHILE i <= col_count DO
            SET @sql = CONCAT(@sql, ', col',i,' VARCHAR(50)');
            SET i = i + 1;
        END WHILE;
        SET @sql = CONCAT(@sql, ')');

        PREPARE stmt FROM @sql; EXECUTE stmt; DEALLOCATE PREPARE stmt;
    END LOOP;

    CLOSE cur;
END$$
DELIMITER ;

DELIMITER $$
CREATE PROCEDURE sp_create_dbs_by_roles()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_role VARCHAR(50);
    DECLARE dbname VARCHAR(80);
    DECLARE tablename VARCHAR(80);
    DECLARE tcount INT;
    DECLARE i INT;

    DECLARE cur CURSOR FOR SELECT name FROM Roles;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    OPEN cur;
    loop_roles: LOOP
        FETCH cur INTO v_role;
        IF done THEN LEAVE loop_roles; END IF;

        SET dbname = CONCAT(v_role, '_db_', UNIX_TIMESTAMP());
        SET @s = CONCAT('CREATE DATABASE ',dbname);
        PREPARE st FROM @s; EXECUTE st; DEALLOCATE PREPARE st;

        SET tcount = FLOOR(1 + RAND()*9);
        SET i = 1;

        WHILE i <= tcount DO
            SET tablename = CONCAT(dbname,'.',v_role,'_',i);
            SET @t = CONCAT('CREATE TABLE ',tablename,' (id INT PRIMARY KEY, txt VARCHAR(100))');
            PREPARE sq FROM @t; EXECUTE sq; DEALLOCATE PREPARE sq;

            SET i = i + 1;
        END WHILE;

    END LOOP;

    CLOSE cur;
END$$
DELIMITER ;

