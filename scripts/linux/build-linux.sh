#!/usr/bin/env bash
# Build the six DBO servers on Linux with clang + CMake + Ninja.
#
# Usage: scripts/linux/build-linux.sh [extra cmake -D args...]
#
# Needs (Ubuntu 24.04): clang lld cmake ninja-build python3 rsync libmariadb-dev
# Third-party sources (Recast/Detour, pugixml) are fetched into third_party/ by
# scripts/deps/fetch-deps.py on the first run.
#
# Env: DBO_BUILD_DIR   build folder              (default: build/linux in the tree)
#      DBO_BUILD_TYPE  CMake build type          (default: RelWithDebInfo)
#      DBO_JOBS        parallel jobs             (default: nproc)
#      DBO_SRC_MIRROR  when the tree is on a Windows drive under WSL (/mnt/<drive>), the code is
#                      first copied to this Linux folder (default: ~/opendbo-linux-src), because
#                      /mnt is slow, case-insensitive and can serve stale file contents to clang.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
JOBS="${DBO_JOBS:-$(nproc)}"
export CC="${CC:-clang}" CXX="${CXX:-clang++}"

python3 "$SRC/scripts/deps/fetch-deps.py"

case "$SRC" in
  /mnt/*)
    MIR="${DBO_SRC_MIRROR:-$HOME/opendbo-linux-src}"
    mkdir -p "$MIR"
    rsync -a --delete --prune-empty-dirs \
          --exclude='.git/' --exclude='x64/' --exclude='Release/' --exclude='Debug/' --exclude='build/' \
          --exclude='NtlLib/Shared/PathEngine-5.10/' --exclude='NtlLib/Shared/NtlPathEngine/' \
          --exclude='__pycache__/' \
          --include='*/' --include='*.[hH]' --include='*.hpp' --include='*.inl' --include='*.[cC]' \
          --include='*.cpp' --include='*.CPP' --include='*.inc' --include='*.ipp' --include='*.hxx' \
          --include='*.def' --include='*.cmake' --include='CMakeLists.txt' --include='*.json' \
          --include='*.txt' --include='*.py' --include='*.sh' --include='*.vcxproj' --exclude='*' \
          "$SRC/NtlLib" "$SRC/DboShared" "$SRC/DboServer" "$SRC/cmake" "$SRC/scripts" "$SRC/third_party" "$MIR/"
    cp "$SRC/CMakeLists.txt" "$MIR/"
    echo "copied sources to $MIR"
    SRC="$MIR"
    ;;
esac

BDIR="${DBO_BUILD_DIR:-$SRC/build/linux}"
# The CMake source lists come from the .vcxproj files: regenerate them so they match the tree.
python3 "$SRC/scripts/linux/gen-cmake-sources.py" --root "$SRC" > /dev/null
cmake -S "$SRC" -B "$BDIR" -G Ninja -DCMAKE_BUILD_TYPE="${DBO_BUILD_TYPE:-RelWithDebInfo}" \
      -DCMAKE_C_COMPILER="$CC" -DCMAKE_CXX_COMPILER="$CXX" "$@"
ninja -C "$BDIR" -j "$JOBS" dbo_all_servers
echo "servers built in $BDIR (AuthServer CharServer ChatServer MasterServer QueryServer GameServer)"
