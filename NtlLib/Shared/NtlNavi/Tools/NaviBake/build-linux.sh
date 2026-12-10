#!/usr/bin/env bash
# Builds NaviDtCheck (Detour-only test harness) and NaviMeshBake (= "NaviBake bake-mesh": Detour data of
# a new map from an OBJ, no PathEngine) on Linux/WSL. The PathEngine modes of NaviBake are Windows only
# (they need the PathEngine DLL to read path_navi_data).
# Usage: build-linux.sh [output dir]   (default ~/dbo-navibake; never inside /mnt/<drive>)
# Env: CXX (default clang++), DBO_DETOUR_ROOT (default <repo>/third_party/recastnavigation-1.6.0).
set -eu
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NAVI="$HERE/../.."
ROOT="$HERE/../../../../.."
RC="${DBO_DETOUR_ROOT:-$ROOT/third_party/recastnavigation-1.6.0}"
OUT="${1:-$HOME/dbo-navibake}"
CXX="${CXX:-clang++}"
case "$OUT" in /mnt/*) echo "output must be on the Linux filesystem: $OUT"; exit 2 ;; esac
[ -f "$RC/Detour/Include/DetourNavMesh.h" ] || { echo "Recast/Detour 1.6.0 not found in $RC (python3 scripts/deps/fetch-deps.py)"; exit 2; }
mkdir -p "$OUT"
"$CXX" -std=c++14 -O2 -Wall -pthread -DNDEBUG -I"$NAVI/Source" -I"$RC/Detour/Include" \
  "$HERE/NaviDtCheck.cpp" "$NAVI/Source/NtlNaviDetourCore.cpp" "$RC"/Detour/Source/*.cpp \
  -o "$OUT/NaviDtCheck"
"$CXX" -std=c++14 -O2 -Wall -pthread -DNDEBUG -DNAVI_BAKE_MESH_STANDALONE -I"$NAVI/Source" -I"$RC/Detour/Include" -I"$RC/Recast/Include" \
  "$HERE/NaviBakeMesh.cpp" "$NAVI/Source/NtlNaviDetourCore.cpp" "$RC"/Detour/Source/*.cpp "$RC"/Recast/Source/*.cpp \
  -o "$OUT/NaviMeshBake"
echo "built $OUT/NaviDtCheck and $OUT/NaviMeshBake"
