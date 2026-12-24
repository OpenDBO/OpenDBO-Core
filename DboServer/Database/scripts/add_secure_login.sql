-- =====================================================================
-- add_secure_login.sql
--
-- PURPOSE:
--   Widens the two password columns of an EXISTING account database so
--   they can hold the salted records SecureLogin writes. Fresh databases
--   created from dbo_acc.sql already have it. The values do not change,
--   and the servers work with it whether SecureLogin is on or off.
--
--   Read docs/LOGIN-SECURITY.md before turning SecureLogin on.
--
-- USAGE:
--   mysql -u root -p dbo_acc < add_secure_login.sql
-- =====================================================================

ALTER TABLE `accounts`
  MODIFY COLUMN `password_hash` varchar(128) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL COMMENT 'password in sha3-256, or a $dbo1$ record when the AuthServer has SecureLogin on',
  MODIFY COLUMN `del_char_pw` varchar(128) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL DEFAULT '87cd084d190e436f147322b90e7384f6a8e0676c99d21ef519ea718e51d45f9c';
