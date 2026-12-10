#!/usr/bin/env bash
# Healthy when every given TCP port is in LISTEN state inside this network namespace.
#
#   dbo-healthcheck <port> [<port> ...]
#
# Reads /proc/net/tcp{,6} instead of connecting: a test connection would open a real
# client/server session on the DBO acceptors (and count against MaxConnection).
set -u
[ "$#" -gt 0 ] || { echo "usage: dbo-healthcheck <port>..." >&2; exit 2; }
listening="$(awk 'FNR > 1 && $4 == "0A" { split($2, a, ":"); print a[2] }' /proc/net/tcp /proc/net/tcp6 2>/dev/null)"
rc=0
for p in "$@"; do
  hex="$(printf '%04X' "$p")"
  if ! grep -qx "$hex" <<<"$listening"; then
    echo "port $p not listening" >&2
    rc=1
  fi
done
exit "$rc"
