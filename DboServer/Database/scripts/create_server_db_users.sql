-- =====================================================================
-- create_server_db_users.sql
--
-- PURPOSE:
--   Creates one MySQL/MariaDB account per schema for the servers, each
--   with data rights (SELECT, INSERT, UPDATE, DELETE) on its own schema
--   only, instead of one account with ALL PRIVILEGES on everything.
--   A bug or SQL injection in one connection then cannot reach the other
--   schemas (dbo_acc holds the password hashes) or drop tables.
--   Optional: nothing runs it automatically. The Docker setup does the
--   same on its own (docker/mysql/initdb/20-dbo-users.sh).
--
--   Accounts and the INI sections that should use them:
--     dbo_acc   [DATABASE_ACCOUNT]    AuthServer, CharServer, QueryServer
--     dbo_char  [DATABASE_CHARACTER]  CharServer, ChatServer, QueryServer
--     dbo_log   [DATABASE_LOG]        AuthServer, ChatServer, QueryServer
--   (ChatServer no longer reads [DATABASE_ACCOUNT].)
--
-- USAGE:
--   1. Default passwords: dbo_acc_pass, dbo_char_pass, dbo_log_pass.
--      Change them below before running on a server others can reach,
--      and replace 'localhost' with the host the servers connect from
--      if the database is on another machine.
--   2. mysql -u root -p < create_server_db_users.sql
--   3. Put the user names and passwords in the INI sections above and
--      restart the servers. Schema changes (the other scripts in this
--      folder) keep running as root.
-- =====================================================================

CREATE USER IF NOT EXISTS 'dbo_acc'@'localhost' IDENTIFIED BY 'dbo_acc_pass';
GRANT SELECT, INSERT, UPDATE, DELETE ON `dbo_acc`.* TO 'dbo_acc'@'localhost';

CREATE USER IF NOT EXISTS 'dbo_char'@'localhost' IDENTIFIED BY 'dbo_char_pass';
GRANT SELECT, INSERT, UPDATE, DELETE ON `dbo_char`.* TO 'dbo_char'@'localhost';

CREATE USER IF NOT EXISTS 'dbo_log'@'localhost' IDENTIFIED BY 'dbo_log_pass';
GRANT SELECT, INSERT, UPDATE, DELETE ON `dbo_log`.* TO 'dbo_log'@'localhost';

FLUSH PRIVILEGES;
