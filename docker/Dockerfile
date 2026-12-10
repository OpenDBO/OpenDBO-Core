# syntax=docker/dockerfile:1.7
#
# OpenDBO servers (6 processes) on Linux. See docs/LINUX-SERVER.md.
#
# ONE image for the 6 servers; the role is chosen at run time:
#   docker run ... opendbo-server:<tag> master|query|char|auth|chat|game|render-config
#
# Build from the repository root. Recast/Detour and pugixml are not in the repository: fetch them
# first (official archives, SHA-256 checked) into third_party/:
#   python3 scripts/deps/fetch-deps.py --all
#   docker build -f docker/Dockerfile -t opendbo-server:dev .
# or `docker compose -f docker/compose.yaml build`.
#
# Stages:
#   toolchain  Ubuntu 24.04 + clang 18 + cmake + ninja + MariaDB Connector/C (libmariadb-dev)
#   build      CMake build of the 6 servers (-fms-extensions -mms-bitfields, required for MSVC packet layout)
#   symbols    unstripped binaries (docker build --target symbols -o type=local,dest=out .)
#   runtime    slim image: binaries + entrypoint + INI templates (default target)

ARG UBUNTU_VERSION=24.04

###############################################################################
FROM ubuntu:${UBUNTU_VERSION} AS toolchain
ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      clang-18 lld-18 llvm-18 cmake ninja-build python3 \
      libmariadb-dev zlib1g-dev ca-certificates \
 && rm -rf /var/lib/apt/lists/*
ENV CC=clang-18 CXX=clang++-18

###############################################################################
FROM toolchain AS build
# RelWithDebInfo keeps symbols for crash analysis (stripped in runtime, kept in `symbols`).
ARG DBO_BUILD_TYPE=RelWithDebInfo
ARG DBO_JOBS=0

WORKDIR /src
# Third-party sources fetched by scripts/deps/fetch-deps.py (not in git).
COPY third_party/pugixml-1.16 ./third_party/pugixml-1.16
COPY third_party/recastnavigation-1.6.0 ./third_party/recastnavigation-1.6.0
# Only what the server build reads (see docker/Dockerfile.dockerignore).
COPY CMakeLists.txt ./
COPY cmake ./cmake
COPY scripts/linux ./scripts/linux
COPY NtlLib ./NtlLib
COPY DboShared ./DboShared
COPY DboServer/Server ./DboServer/Server

# Regenerate the vcxproj -> CMake source lists inside the image (same as scripts/linux/build-linux.sh).
RUN python3 scripts/linux/gen-cmake-sources.py --root /src > /dev/null

RUN cmake -S /src -B /build -G Ninja \
      -DCMAKE_BUILD_TYPE="${DBO_BUILD_TYPE}" \
      -DCMAKE_C_COMPILER=clang-18 -DCMAKE_CXX_COMPILER=clang++-18 \
      -DDBO_LINUX_SHIM=ON -DDBO_LINUX_LAYOUT_FLAGS=ON \
      -DDBO_LINUX_BUILD_EXECUTABLES=ON

# Packet/table layout depends on these two flags: refuse to build without them.
RUN set -e; \
    grep -q -- '-fms-extensions' /build/compile_commands.json; \
    grep -q -- '-mms-bitfields' /build/compile_commands.json; \
    jobs="${DBO_JOBS}"; \
    if [ "$jobs" -le 0 ]; then jobs="$(nproc)"; fi; \
    ninja -C /build -j "$jobs" dbo_all_servers

# Collect the 6 executables wherever CMake put them.
RUN mkdir -p /out/bin \
 && for s in AuthServer MasterServer CharServer ChatServer QueryServer GameServer; do \
      f="$(find /build -type f -name "$s" -perm -u+x | head -n 1)"; \
      [ -n "$f" ] || { echo "missing executable: $s" >&2; exit 1; }; \
      cp "$f" /out/bin/; \
    done

# Runtime binaries are stripped here; /out/bin keeps the symbols for the `symbols` target.
# DBO_STRIP=0 ships them unstripped.
ARG DBO_STRIP=1
RUN mkdir -p /out/run \
 && for f in /out/bin/*; do \
      if [ "${DBO_STRIP}" = 1 ]; then llvm-strip-18 --strip-debug -o "/out/run/$(basename "$f")" "$f"; \
      else cp "$f" /out/run/; fi; \
    done

###############################################################################
FROM scratch AS symbols
COPY --from=build /out/bin/ /

###############################################################################
FROM ubuntu:${UBUNTU_VERSION} AS runtime
ARG DEBIAN_FRONTEND=noninteractive
# libmariadb3 = runtime of libmariadb-dev in Ubuntu 24.04 (same ABI as the build stage).
RUN apt-get update \
 && apt-get install -y --no-install-recommends libmariadb3 zlib1g tzdata ca-certificates \
 && rm -rf /var/lib/apt/lists/* \
 && groupadd --system --gid 10001 dbo \
 && useradd --system --uid 10001 --gid dbo --home-dir /srv/dbo --shell /usr/sbin/nologin dbo \
 && mkdir -p /opt/dbo/bin /opt/dbo/templates /srv/dbo/config /srv/dbo/logs /srv/dbo/resource /etc/dbo/config.d \
 && chown -R dbo:dbo /srv/dbo

COPY --from=build /out/run/ /opt/dbo/bin/

COPY --chmod=0755 docker/bin/dbo-entrypoint.sh    /opt/dbo/bin/dbo-entrypoint
COPY --chmod=0755 docker/bin/dbo-render-config.sh /opt/dbo/bin/dbo-render-config
COPY --chmod=0755 docker/bin/dbo-healthcheck.sh   /opt/dbo/bin/dbo-healthcheck
COPY docker/config/templates/ /opt/dbo/templates/

ENV PATH=/opt/dbo/bin:$PATH \
    DBO_HOME=/srv/dbo \
    DBO_BIN_DIR=/opt/dbo/bin \
    DBO_TEMPLATE_DIR=/opt/dbo/templates \
    DBO_CONFIG_EXTRA_DIR=/etc/dbo/config.d

# Working directory == the Windows ExecutionEnv folder: config/, resource/ and logs/.
WORKDIR /srv/dbo
USER dbo
STOPSIGNAL SIGTERM
ENTRYPOINT ["/opt/dbo/bin/dbo-entrypoint"]
CMD ["help"]
