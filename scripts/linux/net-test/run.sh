#!/usr/bin/env bash
# Linux L3: build NtlNetwork / NtlThread / NtlSystem / NtlPlatform with clang and run the
# loopback test (net_loopback_test.cpp) and the crash-handler test (crash_test.cpp).
#
# Usage: scripts/linux/net-test/run.sh [plain|asan|tsan|all]   (default: all)
# Env:   DBO_SRC_MIRROR (ext4 copy of the sources, default ~/opendbo-linux-src)
#        DBO_BUILD_ROOT (default ~/dbo-linux-build); build dirs are $DBO_BUILD_ROOT/net-<mode>
#        DBO_NO_SYNC=1  build the mirror as it is
#        NET_TEST_THREADS / NET_TEST_SOCKETS / NET_TEST_PACKETS / NET_TEST_CONNECTORS / NET_TEST_PINGPONG
# Never builds under /mnt (WSL reads stale files there); sources are rsync'ed to ext4 first.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$(cd "$HERE/../../.." && pwd)"
MIR="${DBO_SRC_MIRROR:-$HOME/opendbo-linux-src}"
ROOT="${DBO_BUILD_ROOT:-$HOME/dbo-linux-build}"
MODES="${1:-all}"; [ "$MODES" = all ] && MODES="plain asan tsan"
case "$MIR$ROOT" in *"/mnt/"*) echo "DBO_SRC_MIRROR and DBO_BUILD_ROOT must be on the Linux filesystem"; exit 2 ;; esac

if [ "${DBO_NO_SYNC:-0}" != 1 ] && [ "$SRC" != "$MIR" ]; then
  mkdir -p "$MIR"
  rsync -a --checksum --delete --prune-empty-dirs \
        --exclude='.git/' --exclude='x64/' --exclude='Release/' --exclude='Debug/' \
        --exclude='NtlLib/Shared/PathEngine-5.10/' --exclude='NtlLib/Shared/NtlPathEngine/' \
        --exclude='cmake/generated/' --exclude='__pycache__/' \
        --include='*/' --include='*.[hH]' --include='*.hpp' --include='*.inl' --include='*.[cC]' \
        --include='*.cpp' --include='*.CPP' --include='*.inc' --include='*.ipp' --include='*.hxx' --include='*.def' --include='*.cmake' --include='CMakeLists.txt' \
        --include='*.txt' --include='*.py' --include='*.sh' --include='*.supp' --include='*.vcxproj' --exclude='*' \
        "$SRC/NtlLib" "$SRC/DboShared" "$SRC/DboServer" "$SRC/cmake" "$SRC/scripts" "$MIR/" || exit 1
  cp "$SRC/CMakeLists.txt" "$MIR/"
fi
python3 "$MIR/scripts/linux/gen-cmake-sources.py" --root "$MIR" > /dev/null || exit 1

TARGETS="NtlNetwork NtlThread NtlSystem NtlPlatform"
# -Wno-error=return-type: NtlLib/Shared/Util/Threads.h (Loki, pthread branch) returns a value from a
# void function; remove once that header is fixed.
BASE_FLAGS="-g -fno-omit-frame-pointer -Wno-error=return-type"
FAIL=0

for MODE in $MODES; do
  case "$MODE" in
    plain) SAN="" ; OPT="-O2" ;;
    asan)  SAN="-fsanitize=address,undefined -fno-sanitize-recover=undefined -fno-sanitize=vptr,alignment" ; OPT="-O1" ;;
    tsan)  SAN="-fsanitize=thread" ; OPT="-O1" ;;
    *) echo "unknown mode $MODE"; exit 2 ;;
  esac
  BDIR="$ROOT/net-$MODE"
  mkdir -p "$BDIR"
  echo "=== [$MODE] configure + build $TARGETS"
  if [ ! -f "$BDIR/cmake/build.ninja" ]; then
    cmake -S "$MIR" -B "$BDIR/cmake" -G Ninja -DCMAKE_BUILD_TYPE= -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ \
          -DDBO_LINUX_SHIM=ON \
          -DCMAKE_CXX_FLAGS="$BASE_FLAGS $OPT $SAN" -DCMAKE_C_FLAGS="-g $OPT $SAN" \
          > "$BDIR/configure.log" 2>&1 || { cat "$BDIR/configure.log"; exit 1; }
  fi
  OBJS=$(python3 - "$BDIR/cmake/compile_commands.json" $TARGETS <<'PY'
import json,sys,re
cc=json.load(open(sys.argv[1])); t=set(sys.argv[2:])
for e in cc:
    m=re.search(r'CMakeFiles/([^/]+)\.dir/', e.get('output',''))
    if m and m.group(1) in t: print(e['output'])
PY
)
  ninja -C "$BDIR/cmake" -k 0 -j "$(nproc)" $OBJS > "$BDIR/build.log" 2>&1
  echo "    compile errors in these targets: $(grep -c ' error: ' "$BDIR/build.log") (files: $(grep ' error: ' "$BDIR/build.log" | sed 's#:.*##; s#.*/##' | sort -u | tr '\n' ' '))"

  # flags of a NtlNetwork / NtlSystem translation unit, reused for the tests
  { read -r NETFLAGS; read -r SYSFLAGS; } < <(python3 - "$BDIR/cmake/compile_commands.json" <<'PY'
import json,sys,shlex
cc=json.load(open(sys.argv[1]))
def flags(name):
    for e in cc:
        if e['file'].endswith(name):
            a=shlex.split(e['command'])
            out=[]; skip=False
            for x in a[1:]:
                if skip: skip=False; continue
                if x in ('-o','-c','-MF','-MT'): skip=True; continue
                if x.endswith('.cpp') or x in ('-MD',): continue
                out.append(x)
            return ' '.join(shlex.quote(x) for x in out)
print(flags('NtlNetwork/NtlSocket.cpp')); print(flags('NtlSystem/NtlMiniDump.cpp'))
PY
)
  ALLOBJ=$(find "$BDIR/cmake/CMakeFiles/NtlNetwork.dir" "$BDIR/cmake/CMakeFiles/NtlThread.dir" \
                "$BDIR/cmake/CMakeFiles/NtlSystem.dir" "$BDIR/cmake/CMakeFiles/NtlPlatform.dir" -name '*.o' | sort)
  T="$BDIR/test"; mkdir -p "$T"
  eval clang++ $NETFLAGS -c "$MIR/scripts/linux/net-test/net_loopback_test.cpp" -o "$T/net_loopback_test.o" || { FAIL=1; continue; }
  eval clang++ $NETFLAGS -c "$MIR/scripts/linux/net-test/crash_test.cpp" -o "$T/crash_test.o" || { FAIL=1; continue; }
  eval clang++ $NETFLAGS -c "$MIR/scripts/linux/net-test/net_test_stubs.cpp" -o "$T/net_test_stubs.o" || { FAIL=1; continue; }
  # NtlAcceptor uses CNtlBitFlagManager (NtlLib/Shared/Util, another library); compile just that file
  eval clang++ $NETFLAGS -I"$MIR/NtlLib/Shared/Util" -c "$MIR/NtlLib/Shared/Util/NtlBitFlagManager.cpp" -o "$T/NtlBitFlagManager.o" || { FAIL=1; continue; }
  clang++ -m64 $OPT $SAN -rdynamic -o "$T/net_loopback_test" "$T/net_loopback_test.o" "$T/net_test_stubs.o" "$T/NtlBitFlagManager.o" $ALLOBJ -lpthread || { FAIL=1; continue; }
  clang++ -m64 $OPT $SAN -rdynamic -o "$T/crash_test" "$T/crash_test.o" "$T/net_test_stubs.o" "$T/NtlBitFlagManager.o" $ALLOBJ -lpthread || { FAIL=1; continue; }

  echo "=== [$MODE] net_loopback_test"
  export ASAN_OPTIONS="detect_leaks=1:abort_on_error=0:halt_on_error=1"
  export UBSAN_OPTIONS="print_stacktrace=1:halt_on_error=1"
  export TSAN_OPTIONS="halt_on_error=0:second_deadlock_stack=1:report_signal_unsafe=0:suppressions=$MIR/scripts/linux/net-test/tsan.supp"
  ( cd "$T" && ./net_loopback_test > net_loopback_test.log 2>&1 ); rc=$?
  grep -E "^(net_loopback_test|server|raw clients|connectors|engine|PASS|FAIL)|SUMMARY|WARNING: ThreadSanitizer|ERROR: AddressSanitizer|runtime error" "$T/net_loopback_test.log" | sort | uniq -c | sort -rn | head -30
  echo "    exit code $rc (log: $T/net_loopback_test.log)"
  [ $rc -eq 0 ] || FAIL=1
  if grep -q "WARNING: ThreadSanitizer\|ERROR: AddressSanitizer\|runtime error" "$T/net_loopback_test.log"; then FAIL=1; fi

  if [ "$MODE" != tsan ]; then
    echo "=== [$MODE] crash_test"
    # ASan would report the deliberate SIGSEGV itself and exit(1); let CNtlMiniDump handle it
    ( cd "$T" && ASAN_OPTIONS="handle_segv=0:detect_leaks=0" ./crash_test > crash_test.log 2>&1 ); rc=$?
    tail -5 "$T/crash_test.log"
    echo "    exit code $rc (log: $T/crash_test.log)"
    [ $rc -eq 0 ] || FAIL=1
  fi
done
[ $FAIL -eq 0 ] && echo "ALL PASSED" || echo "SOMETHING FAILED"
exit $FAIL
