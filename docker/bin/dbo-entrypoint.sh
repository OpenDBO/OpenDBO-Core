#!/usr/bin/env bash
# DBO server role entrypoint (Docker image and systemd units use the same script).
#
#   dbo-entrypoint <role> [extra args passed to the server]
#
# Roles (binary, INI it reads, as on Windows - see docs/LINUX-SERVER.md):
#   master         MasterServer   ./config/MasterServer.ini  (hard-coded path, no argument)
#   query          QueryServer    ./config/QueryServer.ini   (hard-coded path, no argument)
#   char           CharServer     argv[1] = ./config/CharServer.ini
#   auth           AuthServer     ./config/AuthServer.ini    (hard-coded path, no argument)
#   chat           ChatServer     ./config/ChatServer.ini    (hard-coded path, no argument)
#   game           GameServer     argv[1] = ./config/GameServer.ini (channel 0) or GameServer<N>.ini
#                                 (channel from DBO_CHANNEL)
#   render-config  render every INI into $DBO_HOME/config and exit (dbo-render-config)
#   wait-ready <role> [s]  wait until that role's ports listen (systemd ExecStartPost)
#   help           this text
#
# Env:
#   DBO_HOME           working directory = Windows ExecutionEnv folder (default /srv/dbo)
#   DBO_BIN_DIR        where the binaries are (default /opt/dbo/bin)
#   DBO_CHANNEL        game role only: channel number (0, 1, 8, 9, ...)
#   DBO_RENDER_ON_START=1  render the INIs before starting this role (single-container use;
#                      compose renders once in the dbo-config service instead)
#   DBO_GS_LOG_PATH    must match [SETTINGS] LogPath of the GameServer INI (default logs/gameserver)
#   DBO_SERVER_LINK_KEY  shared secret of the server-to-server links (same value for every server, up to 64
#                      characters); unset = server ports accept links without a key (old behaviour)
set -euo pipefail

DBO_HOME="${DBO_HOME:-/srv/dbo}"
DBO_BIN_DIR="${DBO_BIN_DIR:-/opt/dbo/bin}"
role="${1:-help}"
[ "$#" -gt 0 ] && shift

log() { printf '[dbo-entrypoint] %s\n' "$*" >&2; }
die() { log "ERROR: $*"; exit 1; }

usage() { awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"; }

game_ini_name() {  # channel -> INI file name used on Windows (GameServer.ini, GameServer<N>.ini)
  if [ "$1" = 0 ]; then echo "GameServer.ini"; else echo "GameServer$1.ini"; fi
}

ini_get() {  # ini_get <file> <section> <key> : first value, trimmed, CR removed
  awk -v sec="$2" -v key="$3" '
    { sub(/\r$/, "") }
    /^[ \t]*\[/ { s=$0; sub(/^[ \t]*\[/, "", s); sub(/\][ \t]*$/, "", s); insec=(s==sec); next }
    insec && /^[ \t]*[^;#]/ {
      k=$0; sub(/=.*/, "", k); gsub(/^[ \t]+|[ \t]+$/, "", k)
      if (k==key) { v=$0; sub(/^[^=]*=/, "", v); gsub(/^[ \t]+|[ \t]+$/, "", v); print v; exit }
    }' "$1"
}

ports_of() {  # ports_of <role> : TCP ports the role listens on, read from its rendered INI
  local c="$DBO_HOME/config" f
  case "$1" in
    master) for s in "Auth Accept" "Char Accept" "Chat Accept" "Game Accept" "WEB Accept"; do ini_get "$c/MasterServer.ini" "$s" Port; done ;;
    query)  for s in "Chat Accept" "Game Accept" "Char Accept"; do ini_get "$c/QueryServer.ini" "$s" Port; done ;;
    char)   ini_get "$c/CharServer.ini" "Char Server" Port ;;
    auth)   ini_get "$c/AuthServer.ini" "Auth Server" Port ;;
    chat)   ini_get "$c/ChatServer.ini" "Chat Server" Port; ini_get "$c/ChatServer.ini" "Chat Server" Server_Accept_Port ;;
    game)   f="$c/$(game_ini_name "${DBO_CHANNEL:?DBO_CHANNEL}")"; ini_get "$f" "Game Server" Port ;;
    *) die "unknown role '$1'" ;;
  esac
}

case "$role" in
  help|-h|--help) usage; exit 0 ;;
  render-config)  exec "$DBO_BIN_DIR/dbo-render-config" "$@" ;;
  # wait-ready <role> [seconds]: block until the role's ports are LISTENing (systemd ExecStartPost).
  wait-ready)
    r="${1:?wait-ready <role> [seconds]}"; t="${2:-300}"
    mapfile -t ports < <(ports_of "$r" | grep -E '^[0-9]+$')
    [ "${#ports[@]}" -gt 0 ] || die "no ports found for role $r"
    for ((i = 0; i < t; i++)); do
      "$DBO_BIN_DIR/dbo-healthcheck" "${ports[@]}" 2>/dev/null && { log "$r ready (${ports[*]})"; exit 0; }
      sleep 1
    done
    die "$r: ports ${ports[*]} not listening after ${t}s" ;;
  master) bin=MasterServer; ini=MasterServer.ini; pass_ini=0 ;;
  query)  bin=QueryServer;  ini=QueryServer.ini;  pass_ini=0 ;;
  char)   bin=CharServer;   ini=CharServer.ini;   pass_ini=1 ;;
  auth)   bin=AuthServer;   ini=AuthServer.ini;   pass_ini=0 ;;
  chat)   bin=ChatServer;   ini=ChatServer.ini;   pass_ini=0 ;;
  game)
    [ -n "${DBO_CHANNEL:-}" ] || die "role game needs DBO_CHANNEL"
    case "$DBO_CHANNEL" in *[!0-9]*) die "DBO_CHANNEL must be a number: '$DBO_CHANNEL'" ;; esac
    bin=GameServer; ini="$(game_ini_name "$DBO_CHANNEL")"; pass_ini=1 ;;
  *) usage; die "unknown role '$role'" ;;
esac

cd "$DBO_HOME" || die "DBO_HOME '$DBO_HOME' does not exist"

if [ "${DBO_RENDER_ON_START:-0}" = 1 ]; then
  "$DBO_BIN_DIR/dbo-render-config" --only "$ini"
fi

[ -f "config/$ini" ] || die "config/$ini is missing (run the render-config role or mount the INI)"
[ -x "$DBO_BIN_DIR/$bin" ] || die "$DBO_BIN_DIR/$bin is missing or not executable"

# Log folders: the servers open their log file at start-up and exit if the folder is missing.
mkdir -p logs/authserver logs/masterserver logs/queryserver logs/chatserver logs/charserver
case "$role" in
  char)
    sid="$(ini_get "config/$ini" "Char Server" "ServerID")"
    mkdir -p "logs/charserver/index_${sid:-0}" ;;
  game)
    lp="$(ini_get "config/$ini" "SETTINGS" "LogPath")"
    lp="${lp:-${DBO_GS_LOG_PATH:-logs/gameserver}}"
    lp="${lp//\\//}"
    mkdir -p "$lp/channel$DBO_CHANNEL" ;;
esac

# Data folders GameServer needs (read-only is fine). Warn only: the INI may point elsewhere.
if [ "$role" = game ]; then
  for k in "TABLE:Path" "Play Script:DataPath" "AI Script:DataPath" "World Play Script:DataPath" \
           "Time Quest Script:DataPath" "Graphic Data:WorldDataPath" "Navigator:DataPath" "SETTINGS:TsPath"; do
    p="$(ini_get "config/$ini" "${k%%:*}" "${k#*:}")"; p="${p//\\//}"
    [ -z "$p" ] || [ -e "$p" ] || log "WARNING: [${k%%:*}] ${k#*:} = $p does not exist under $DBO_HOME"
  done
fi

[ -n "${DBO_SERVER_LINK_KEY:-}" ] || log "WARNING: DBO_SERVER_LINK_KEY is not set: server ports accept links without a key"

args=()
[ "$pass_ini" = 1 ] && args+=("./config/$ini")
log "starting $bin ${args[*]:-} (cwd $DBO_HOME)"
# exec: the server is PID 1's child under tini/`init: true` (or the systemd main PID) and gets SIGTERM directly.
exec "$DBO_BIN_DIR/$bin" "${args[@]}" "$@"
