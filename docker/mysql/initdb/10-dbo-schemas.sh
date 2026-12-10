#!/usr/bin/env bash
# First-start initialisation of the DBO databases for the official mariadb image.
# Runs ONLY when the data volume is empty (docker-entrypoint-initdb.d). The image sources this file
# (it is not executable in the checkout), so docker_process_sql / docker_sql_escape_string_literal exist.
#
# Env (from compose):
#   DBO_DB_USER / DBO_DB_PASSWORD   application account, granted on the three schemas
#   DBO_DB_ACC / DBO_DB_CHAR / DBO_DB_LOG   schema names (dbo_acc, dbo_char, dbo_log)
#   DBO_DB_INIT_MODE   empty (default): create schemas + account only, then restore your own dump by hand
#                      base: also load /dbo-sql/base/{dbo_acc,dbo_char,dbo_log}.sql (repo DboServer/Database)
# Migrations: every *.sql in /dbo-sql/migrations/<schema>/ is applied in name order after the base load
# (also in "empty" mode). The repo scripts in DboServer/Database/scripts do not say which schema
# they target, so they are NOT picked up automatically: copy them into the right subfolder.

dbo_acc="${DBO_DB_ACC:-dbo_acc}"
dbo_char="${DBO_DB_CHAR:-dbo_char}"
dbo_log="${DBO_DB_LOG:-dbo_log}"

if [ -z "${DBO_DB_USER:-}" ] || [ -z "${DBO_DB_PASSWORD:-}" ]; then
  echo "[dbo-init] DBO_DB_USER / DBO_DB_PASSWORD missing" >&2
  exit 1
fi

# The image sources *.sh files that are not executable and RUNS the executable ones in a subshell, where
# the entrypoint helpers do not exist (from a Windows checkout or bind mount the file can look executable,
# and mariadb:10.4 had no helpers to source at all). Same behaviour without them: while initdb runs the
# server listens on its socket with the root password already set.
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

user_esc="$(docker_sql_escape_string_literal "$DBO_DB_USER")"
pass_esc="$(docker_sql_escape_string_literal "$DBO_DB_PASSWORD")"

docker_process_sql <<SQL
CREATE DATABASE IF NOT EXISTS \`$dbo_acc\`;
CREATE DATABASE IF NOT EXISTS \`$dbo_char\`;
CREATE DATABASE IF NOT EXISTS \`$dbo_log\`;
CREATE USER IF NOT EXISTS '$user_esc'@'%' IDENTIFIED BY '$pass_esc';
GRANT ALL PRIVILEGES ON \`$dbo_acc\`.* TO '$user_esc'@'%';
GRANT ALL PRIVILEGES ON \`$dbo_char\`.* TO '$user_esc'@'%';
GRANT ALL PRIVILEGES ON \`$dbo_log\`.* TO '$user_esc'@'%';
FLUSH PRIVILEGES;
SQL
echo "[dbo-init] schemas $dbo_acc $dbo_char $dbo_log and the application account are ready"

if [ "${DBO_DB_INIT_MODE:-empty}" = base ]; then
  for pair in "dbo_acc:$dbo_acc" "dbo_char:$dbo_char" "dbo_log:$dbo_log"; do
    f="/dbo-sql/base/${pair%%:*}.sql"
    if [ -f "$f" ]; then
      echo "[dbo-init] loading $f into ${pair#*:}"
      docker_process_sql --database="${pair#*:}" < "$f"
    else
      echo "[dbo-init] WARNING: $f not found" >&2
    fi
  done
fi

for pair in "dbo_acc:$dbo_acc" "dbo_char:$dbo_char" "dbo_log:$dbo_log"; do
  d="/dbo-sql/migrations/${pair%%:*}"
  [ -d "$d" ] || continue
  for f in $(find "$d" -maxdepth 1 -type f -name '*.sql' | sort); do
    echo "[dbo-init] applying $f to ${pair#*:}"
    docker_process_sql --database="${pair#*:}" < "$f"
  done
done
