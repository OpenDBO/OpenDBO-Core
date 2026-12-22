#!/usr/bin/env bash
# Application accounts for the DBO databases, one per schema (official mariadb image, docker-entrypoint-initdb.d).
# Runs after 10-dbo-schemas.sh on the first start, and can be run again by hand on an existing volume:
#
#   docker compose -f docker/compose.yaml exec db bash /docker-entrypoint-initdb.d/20-dbo-users.sh
#
# Accounts (password DBO_DB_PASSWORD for all three):
#   <DBO_DB_USER>_acc    data rights on dbo_acc only   (auth, char, query)
#   <DBO_DB_USER>_char   data rights on dbo_char only  (char, chat, query)
#   <DBO_DB_USER>_log    data rights on dbo_log only   (auth, chat, query)
# Data rights = SELECT, INSERT, UPDATE, DELETE. No DDL and no GRANT: schema changes and migrations run as root.
# A bug or injection in one connection can then not reach the other schemas (the account table holds the
# password hashes). compose renders the INIs with the same names (DBO_DB_ACC_USER, ...).

dbo_acc="${DBO_DB_ACC:-dbo_acc}"
dbo_char="${DBO_DB_CHAR:-dbo_char}"
dbo_log="${DBO_DB_LOG:-dbo_log}"

if [ -z "${DBO_DB_USER:-}" ] || [ -z "${DBO_DB_PASSWORD:-}" ]; then
  echo "[dbo-init] DBO_DB_USER / DBO_DB_PASSWORD missing" >&2
  exit 1
fi

# Same fallbacks as 10-dbo-schemas.sh: run by hand (docker compose exec) or as an executable file the
# entrypoint helpers do not exist. The server listens on its socket and root has its password.
if ! declare -F docker_process_sql >/dev/null; then
  dbo_client="$(command -v mariadb || command -v mysql)"
  docker_process_sql() {
    MYSQL_PWD="${MARIADB_ROOT_PASSWORD:-${MYSQL_ROOT_PASSWORD:-}}" "$dbo_client" --protocol=socket -uroot "$@"
  }
fi
if ! declare -F docker_sql_escape_string_literal >/dev/null; then
  docker_sql_escape_string_literal() {
    local s="${1//\\/\\\\}"
    printf '%s' "${s//\'/\\\'}"
  }
fi

pass_esc="$(docker_sql_escape_string_literal "$DBO_DB_PASSWORD")"

sql=""
for pair in "acc:$dbo_acc" "char:$dbo_char" "log:$dbo_log"; do
  user_esc="$(docker_sql_escape_string_literal "${DBO_DB_USER}_${pair%%:*}")"
  sql+="CREATE USER IF NOT EXISTS '$user_esc'@'%' IDENTIFIED BY '$pass_esc';
ALTER USER '$user_esc'@'%' IDENTIFIED BY '$pass_esc';
GRANT SELECT, INSERT, UPDATE, DELETE ON \`${pair#*:}\`.* TO '$user_esc'@'%';
"
done

docker_process_sql <<SQL
$sql
FLUSH PRIVILEGES;
SQL
echo "[dbo-init] accounts ${DBO_DB_USER}_acc, ${DBO_DB_USER}_char, ${DBO_DB_USER}_log are ready"
