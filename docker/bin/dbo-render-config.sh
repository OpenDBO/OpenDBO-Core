#!/usr/bin/env bash
# Render the DBO server INIs from environment variables (Docker and systemd).
#
#   dbo-render-config [--only <IniName>] [--out <dir>]
#
# Output: $DBO_HOME/config (or --out). Every server reads its INI from ./config/ relative to its
# working directory, exactly like the Windows ExecutionEnv folder.
#
# Sources, in this order:
#   1. $DBO_CONFIG_EXTRA_DIR/files/*      copied verbatim (any side file a server reads from config/)
#   2. $DBO_TEMPLATE_DIR/*.ini.tmpl       rendered with ${VAR} / ${VAR:-default}   (DBO_CONFIG_MODE=template)
#   3. $DBO_CONFIG_EXTRA_DIR/extra/<IniName>         merged into that INI (same section+key = override,
#      $DBO_CONFIG_EXTRA_DIR/extra/GameServer-all.ini  new keys/sections appended); GameServer-all goes into
#                                                     every GameServer*.ini before the per-channel file.
# DBO_CONFIG_MODE=copy skips step 2: the 6 main INIs must come from files/ (migration from Windows as-is;
# then the addresses inside must already be valid for Linux).
#
# Secrets: any variable FOO may be given as FOO_FILE=<path> (Docker/systemd credentials); the file's
# content (first line) is used. Values are never printed.
#
# Channels: DBO_GAME_CHANNELS="0 1 9" -> GameServer.ini (ch 0), GameServer1.ini, GameServer9.ini.
# Per channel: DBO_GS_PORT_<N> (defaults 0:30000, N:3000N, i.e. 30000 + N),
#              DBO_GS_NAME_<N> (default "Channel <N>").
set -euo pipefail
umask 027

DBO_HOME="${DBO_HOME:-/srv/dbo}"
DBO_TEMPLATE_DIR="${DBO_TEMPLATE_DIR:-/opt/dbo/templates}"
DBO_CONFIG_EXTRA_DIR="${DBO_CONFIG_EXTRA_DIR:-/etc/dbo/config.d}"
DBO_CONFIG_MODE="${DBO_CONFIG_MODE:-template}"
OUT="$DBO_HOME/config"
ONLY=""

while [ "$#" -gt 0 ]; do
  case "$1" in
    --only) ONLY="$2"; shift 2 ;;
    --out)  OUT="$2"; shift 2 ;;
    -h|--help) awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

log() { printf '[dbo-render-config] %s\n' "$*" >&2; }
die() { log "ERROR: $*"; exit 1; }

# ---------------------------------------------------------------- secrets: FOO_FILE -> FOO
while IFS='=' read -r name _; do
  case "$name" in DBO_*_FILE) ;; *) continue ;; esac
  base="${name%_FILE}"
  [ -n "${!base:-}" ] && die "both $base and $name are set"
  f="${!name}"
  [ -r "$f" ] || die "$name points to an unreadable file"
  IFS= read -r val < "$f" || true
  export "$base=${val%$'\r'}"
done < <(env)

# ---------------------------------------------------------------- derived defaults
: "${DBO_CLIENT_BIND:=0.0.0.0}"
# server-to-server ports (master, query, chat server port) stay on loopback unless the deployment says otherwise
# (compose sets 0.0.0.0: every server has its own container address on the private dbo-net)
: "${DBO_INTERNAL_BIND:=127.0.0.1}"
: "${DBO_MASTER_HOST:=127.0.0.1}"
: "${DBO_QUERY_HOST:=127.0.0.1}"
: "${DBO_CHAT_HOST:=127.0.0.1}"
: "${DBO_DB_HOST:=127.0.0.1}"
: "${DBO_DB_PORT:=3306}"
for s in ACC CHAR LOG; do
  for k in HOST PORT USER PASSWORD; do
    v="DBO_DB_${s}_${k}"; d="DBO_DB_${k}"
    if [ -z "${!v:-}" ] && [ -n "${!d:-}" ]; then export "$v=${!d}"; fi
  done
done
: "${DBO_DB_ACC:=dbo_acc}" "${DBO_DB_CHAR:=dbo_char}" "${DBO_DB_LOG:=dbo_log}"
: "${DBO_GAME_CHANNELS:=0 1 9}"
export DBO_CLIENT_BIND DBO_INTERNAL_BIND DBO_MASTER_HOST DBO_QUERY_HOST DBO_CHAT_HOST DBO_DB_HOST DBO_DB_PORT \
       DBO_DB_ACC DBO_DB_CHAR DBO_DB_LOG

is_ipv4() {
  local ip="$1" IFS=. a
  [[ $ip =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}$ ]] || return 1
  for a in $ip; do [ "$a" -le 255 ] || return 1; done
}

if [ "$DBO_CONFIG_MODE" = template ]; then
  [ -n "${DBO_PUBLIC_ADDRESS:-}" ] || die "DBO_PUBLIC_ADDRESS is required (IP the game client connects to)"
  for s in ACC CHAR LOG; do
    for k in USER PASSWORD; do v="DBO_DB_${s}_${k}"; [ -n "${!v:-}" ] || die "$v (or DBO_DB_$k) is required"; done
  done
  # NtlConnector/NtlAcceptor use inet_addr(): server-to-server and bind addresses must be IPv4 literals,
  # host names do not work there. PublicAddress is sent to the client as an IP string.
  for v in DBO_PUBLIC_ADDRESS DBO_CLIENT_BIND DBO_INTERNAL_BIND DBO_MASTER_HOST DBO_QUERY_HOST DBO_CHAT_HOST; do
    is_ipv4 "${!v}" || die "$v='${!v}' must be an IPv4 address (the servers call inet_addr, no DNS)"
  done
fi

# ---------------------------------------------------------------- template renderer
MISSING=()
render_file() {  # render_file <template> <output>
  local line out name def has rest
  local re='^([^$]*)\$\{([A-Za-z_][A-Za-z0-9_]*)(:-([^}]*))?\}(.*)$'
  MISSING=()
  : > "$2"
  while IFS= read -r line || [ -n "$line" ]; do
    line="${line%$'\r'}"
    out=""
    while [[ $line =~ $re ]]; do
      out+="${BASH_REMATCH[1]}"; name="${BASH_REMATCH[2]}"
      has=0; [ -n "${BASH_REMATCH[3]}" ] && has=1; def="${BASH_REMATCH[4]}"; rest="${BASH_REMATCH[5]}"
      if [ -n "${!name:-}" ]; then
        case "${!name}" in *$'\n'*|*$'\r'*) die "$name contains a line break" ;; esac
        out+="${!name}"
      elif [ "$has" = 1 ]; then
        out+="$def"
      else
        MISSING+=("$name"); out+="<missing:$name>"
      fi
      line="$rest"
    done
    printf '%s\n' "$out$line" >> "$2"
  done < "$1"
  [ "${#MISSING[@]}" = 0 ] || die "$(basename "$1"): unset variables: ${MISSING[*]}"
}

# merge_ini <base> <extra> : same [section] + key (case-insensitive) -> extra wins; new keys are added at the
# end of their section; new sections are appended. Comments of <extra> are dropped.
merge_ini() {
  local tmp="$1.merge.$$"
  awk -v extra="$2" '
    function trim(s) { gsub(/^[ \t]+|[ \t]+$/, "", s); return s }
    function secname(l,  s) { s=l; sub(/^[ \t]*\[/, "", s); sub(/\][ \t]*$/, "", s); return tolower(trim(s)) }
    function keyname(l,  k) { k=l; sub(/=.*/, "", k); return tolower(trim(k)) }
    function flush(sec,  i) {
      for (i = 1; i <= nk[sec]; i++) if (!used[sec SUBSEP i]) { print kline[sec SUBSEP i]; used[sec SUBSEP i] = 1 }
      done[sec] = 1
    }
    BEGIN {
      cur = ""; ns = 0
      while ((getline l < extra) > 0) {
        sub(/\r$/, "", l)
        if (l ~ /^[ \t]*\[/) { cur = secname(l); if (!(cur in hdr)) { hdr[cur] = l; order[++ns] = cur }; continue }
        if (l ~ /^[ \t]*([;#]|$)/ || l !~ /=/) continue
        k = keyname(l)
        if ((cur SUBSEP k) in idx) { kline[cur SUBSEP idx[cur SUBSEP k]] = l; continue }
        idx[cur SUBSEP k] = ++nk[cur]; kline[cur SUBSEP nk[cur]] = l
      }
      cur = ""
    }
    { sub(/\r$/, "") }
    /^[ \t]*\[/ { if (cur != "" || NR > 1) flush(cur); cur = secname($0); print; next }
    /^[ \t]*[^;#\[ \t][^=]*=/ {
      k = keyname($0)
      if ((cur SUBSEP k) in idx) { i = idx[cur SUBSEP k]; if (!used[cur SUBSEP i]) { print kline[cur SUBSEP i]; used[cur SUBSEP i] = 1 }; next }
    }
    { print }
    END {
      flush(cur)
      for (j = 1; j <= ns; j++) { s = order[j]; if (done[s]) continue; print ""; print hdr[s]; flush(s) }
    }' "$1" > "$tmp"
  mv -f "$tmp" "$1"
}

mkdir -p "$OUT"
want() { [ -z "$ONLY" ] || [ "$ONLY" = "$1" ]; }

# 1. verbatim files (always all of them, also with --only: the servers read several side INIs)
if [ -d "$DBO_CONFIG_EXTRA_DIR/files" ]; then
  for f in "$DBO_CONFIG_EXTRA_DIR"/files/*; do
    [ -f "$f" ] || continue
    cp -f "$f" "$OUT/$(basename "$f")"
  done
fi

finish_ini() {  # finish_ini <IniName> <tmpfile> [is_game]
  local name="$1" tmp="$2"
  if [ "${3:-0}" = 1 ] && [ -f "$DBO_CONFIG_EXTRA_DIR/extra/GameServer-all.ini" ]; then
    merge_ini "$tmp" "$DBO_CONFIG_EXTRA_DIR/extra/GameServer-all.ini"
  fi
  if [ -f "$DBO_CONFIG_EXTRA_DIR/extra/$name" ]; then
    merge_ini "$tmp" "$DBO_CONFIG_EXTRA_DIR/extra/$name"
  fi
  chmod 0640 "$tmp"
  mv -f "$tmp" "$OUT/$name"
  log "wrote config/$name"
}

if [ "$DBO_CONFIG_MODE" = copy ]; then
  for n in MasterServer.ini QueryServer.ini CharServer.ini AuthServer.ini ChatServer.ini; do
    want "$n" || continue
    [ -f "$OUT/$n" ] || die "DBO_CONFIG_MODE=copy but $DBO_CONFIG_EXTRA_DIR/files/$n is missing"
  done
  log "copy mode: INIs taken as-is from $DBO_CONFIG_EXTRA_DIR/files"
  exit 0
fi
[ "$DBO_CONFIG_MODE" = template ] || die "DBO_CONFIG_MODE must be template or copy"

# 2. the 5 single-instance servers
for n in MasterServer QueryServer CharServer AuthServer ChatServer; do
  want "$n.ini" || continue
  tmp="$OUT/.$n.ini.tmp"
  render_file "$DBO_TEMPLATE_DIR/$n.ini.tmpl" "$tmp"
  finish_ini "$n.ini" "$tmp"
done

# 3. one GameServer INI per channel
default_port() { case "$1" in [0-9]) echo $((30000 + $1));; *) echo "";; esac; }
for ch in $DBO_GAME_CHANNELS; do
  case "$ch" in *[!0-9]*|'') die "DBO_GAME_CHANNELS: '$ch' is not a channel number" ;; esac
  if [ "$ch" = 0 ]; then n=GameServer.ini; else n="GameServer$ch.ini"; fi
  want "$n" || continue
  pv="DBO_GS_PORT_$ch"; nv="DBO_GS_NAME_$ch"
  GS_CHANNEL="$ch"
  GS_PORT="${!pv:-$(default_port "$ch")}"
  GS_CHANNEL_NAME="${!nv:-Channel $ch}"
  [ -n "$GS_PORT" ] || die "no default port for channel $ch: set $pv"
  export GS_CHANNEL GS_PORT GS_CHANNEL_NAME
  tmp="$OUT/.$n.tmp"
  render_file "$DBO_TEMPLATE_DIR/GameServer.ini.tmpl" "$tmp"
  finish_ini "$n" "$tmp" 1
done
