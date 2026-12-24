# Running the OpenDBO servers on Linux (native or Docker)

The six servers (Master, Query, Char, Auth, Chat, Game) build on Linux with clang and run there
unchanged: same INI files, same `resource/` data, same database. The Windows/MSVC build
(`DboServer.sln`) is not affected and keeps working as before.

Navigation goes through a small router (`NtlLib/Shared/NtlNavi`) that can serve each world with
the original PathEngine backend or with a new Recast/Detour backend. PathEngine stays the default
on Windows; on Linux (where the PathEngine DLL cannot load) the Detour backend is used.

- [What is in this change](#what-is-in-this-change)
- [Building on Linux](#building-on-linux)
- [Running with Docker](#running-with-docker)
- [Running natively with systemd](#running-natively-with-systemd)
- [Choosing the navigation backend](#choosing-the-navigation-backend)
- [Baking Detour data](#baking-detour-data)
- [Limits and notes](#limits-and-notes)

## What is in this change

| Area | Files |
|---|---|
| CMake build next to the vcxproj files | `CMakeLists.txt`, `cmake/*.cmake`, `cmake/generated/` (not committed: source lists generated from the vcxproj files by `scripts/linux/gen-cmake-sources.py`) |
| Portability layer | `NtlLib/Shared/NtlPlatform/` (Win32 types and APIs the servers use, on POSIX; IOCP over epoll; `NTL_W("...")` wide literals; `NtlWString`) |
| Portability fixes in the sources | MSVC-only constructs rewritten so both compilers accept them (`scripts/linux/fix-*.py` are the idempotent rewrites that were applied) |
| Linux replacements | `NtlPdhLinux.cpp` (performance counters), `NtlXMLDoc*Linux*` (pugixml instead of MSXML) |
| Navigation router + Detour backend | `NtlNaviRouter.*`, `NtlNaviDetour*.*`, `NtlNaviDetourFormat.h`; `[Navigator] Backend` in `GameServer.cpp` / `GameMain.cpp` |
| Offline navigation tools | `NtlLib/Shared/NtlNavi/Tools/NaviBake/` (bake, check, mesh bake) |
| Third-party dependencies | `scripts/deps/deps.json` + `fetch-deps.py` (recastnavigation 1.6.0, pugixml 1.16, from their official release archives, SHA-256 pinned) |
| Packaging | `docker/` (image, compose stack, INI templates), `deploy/systemd/` (units for a native install) |

## Building on Linux

Requirements (Ubuntu 24.04 / Debian 12 package names):

```sh
sudo apt install clang lld cmake ninja-build python3 rsync libmariadb-dev
```

Then, from the repository root:

```sh
scripts/linux/build-linux.sh
```

The script:

1. downloads the third-party dependencies into `third_party/` (`python3 scripts/deps/fetch-deps.py --all`;
   every archive is checked against the SHA-256 in `scripts/deps/deps.json`),
2. regenerates the CMake source lists from the vcxproj files (`scripts/linux/gen-cmake-sources.py`),
3. configures with `cmake -G Ninja` and builds the `dbo_all_servers` target in `build/linux`.

When the checkout lives on a Windows drive under WSL (`/mnt/c/...`, `/mnt/d/...`) the script first mirrors
it to `~/opendbo-linux-src` with rsync, because building on the Windows file system through WSL is very slow.

The binaries are `build/linux/{MasterServer,QueryServer,CharServer,AuthServer,ChatServer,GameServer}`
(inside the mirror when the script made one).
Run them from a folder laid out like `DboServer/ExecutionEnv` (a `config/` folder with the INIs and the
`resource/` folder next to it), exactly as on Windows:

```sh
cd DboServer/ExecutionEnv
/path/to/build/linux/MasterServer
/path/to/build/linux/GameServer ./config/GameServer.ini
```

Remember that on Linux file names are case sensitive: `config/`, `resource/` and the INI names must match
what the servers open.

Notes on the toolchain: the code relies on MSVC layout and extensions, so the build uses clang with
`-fms-extensions -mms-bitfields`. On Linux `WCHAR` is `char16_t` (2 bytes, like Windows), so packet
structures and table files keep their Windows layout. GCC is not supported.

## Running with Docker

`docker/compose.yaml` runs MariaDB plus the six servers, each in its own container, started in dependency
order (db, master, query, char, auth, chat, game channels). Each step waits until the previous server has
its TCP ports listening.

```sh
cp docker/env.example docker/.env     # set the passwords and DBO_PUBLIC_ADDRESS
python3 scripts/deps/fetch-deps.py --all
docker compose -f docker/compose.yaml up -d --build
docker compose -f docker/compose.yaml --profile ch9 up -d    # also start channel 9
```

- The image (`docker/Dockerfile`) builds the servers in a clang stage and copies only the binaries into a slim
  runtime image.
- The INIs are rendered by the one-shot `dbo-config` service from `docker/config/templates/*.ini.tmpl` and
  the variables in `.env`. Database passwords never live in a file in the repository; every variable can
  also be passed as `<NAME>_FILE` pointing to a Docker secret.
- Extra settings: mount a folder as `DBO_CONFIG_EXTRA_DIR` (see `docker/config.d.example/README.txt`).
  Files in `extra/` are merged into the rendered INIs (same section and key overrides the template).
- `DBO_RESOURCE_DIR` defaults to `DboServer/ExecutionEnv/resource` of this repository and is mounted read-only.
- On the first start the database container creates `dbo_acc`, `dbo_char`, `dbo_log` and, with
  `DBO_DB_INIT_MODE=base` (default), loads `DboServer/Database/*.sql`.
- The servers use one database account per schema (`<DBO_DB_USER>_acc`, `_char`, `_log`), each with
  SELECT, INSERT, UPDATE, DELETE on its own schema only. A volume created before this change still has the single
  `DBO_DB_USER` account: create the new ones once with
  `docker compose -f docker/compose.yaml exec db bash /docker-entrypoint-initdb.d/20-dbo-users.sh`, then drop the old
  account (`DROP USER 'dbo'@'%';` as root).
- `DBO_SERVER_LINK_KEY` (required) is a shared secret the servers send when they connect to master, query and
  the chat server port; links without it are dropped. On a native install put it in `/etc/dbo/dbo.env`: when it
  is unset the server ports accept any link, as before. Use the same value for every server.
- **The server-to-server ports must never be reachable from the internet**: 40000-40005 (master), 41000-41002 (query) and
  21400 (chat, for the game servers). Compose does not publish them. To run servers on several machines, connect the machines
  through a private link such as WireGuard, bind the ports to its address (`DBO_INTERNAL_BIND`), and let the firewall accept
  them only from the other servers. The link key is sent unencrypted, so it does not replace the private link.
- `DBO_AUTH_SECURE_LOGIN` turns on salted password storage and logins that can't be replayed. It is off by default; read
  [LOGIN-SECURITY.md](LOGIN-SECURITY.md) first.
- The servers talk to each other by IPv4 (the INIs go through `inet_addr`), so every container has a fixed
  address on the `dbo-net` network (`172.30.40.0/24` by default, configurable).
- `DBO_PUBLIC_ADDRESS` is the IPv4 address the game client connects to. Ports published on the host:
  20200 (auth), 20300 (char), 20400 (chat), 30000 + channel (game).

## Running natively with systemd

`deploy/systemd/` has one unit per server plus `dbo-game@.service` for the game channels
(`dbo-game@0`, `dbo-game@9`, ...) and `dbo.target` to start and stop them together. They use the same
scripts as the Docker image (`docker/bin/dbo-entrypoint.sh`, `dbo-render-config.sh`), installed into
`/opt/dbo/bin`, with the templates in `/opt/dbo/templates`, the variables in `/etc/dbo/dbo.env`
(same names as `docker/env.example`) and the working folder `/srv/dbo` (with `resource/` inside).

## Choosing the navigation backend

All settings live in the `[Navigator]` section of `GameServer*.ini`. Without the new keys the server behaves
exactly as before (PathEngine for every world).

```ini
[Navigator]
PathEngineDllName = resource/server_data/path_engine/PathEngine_x64_new.dll
DataPath = resource/server_data/path_navi_data
EnableNavigator = false
; new keys, all optional:
Backend = detour
BackendOverride = 1:pathengine,2:shadow
DetourDataPath = resource/server_data/path_navi_detour
ShadowSampleRate = 100
ShadowLogPath = ./logs/navi_shadow.log
SelfTest = 0
```

| Key | Meaning |
|---|---|
| `Backend` | Default engine for every world: `pathengine` (default when absent), `detour` or `shadow`. |
| `BackendOverride` | Per-world exceptions, `worldId:backend` separated by commas. |
| `DetourDataPath` | Folder with the baked Detour data. Default: `path_navi_detour` next to `DataPath`. |
| `ShadowSampleRate` | `shadow` only: 1 of every N queries is also asked to Detour and compared, on the calling thread (default 100). |
| `ShadowLogPath` | `shadow` only: where differences between the engines are written (default `./logs/navi_shadow.log`). |
| `SelfTest` | If greater than 0, after loading, every world served by Detour answers that many random queries (nearest point, height, line test, path) and the results and timings are printed to the console. Meant for checking a bake, keep it at 0 in production. |

- `pathengine`: original behaviour. Windows only: a Linux build has no PathEngine, logs a warning and
  serves the worlds that have baked Detour data with Detour (the others get no navigation).
- `detour`: Recast/Detour navigation meshes baked from the same worlds. Works on Windows and Linux.
- `shadow`: PathEngine answers the game, and 1 of every `ShadowSampleRate` queries is also asked to Detour on the same
  thread; differences are logged. Use it
  on Windows to validate a Detour bake against PathEngine on real traffic before switching.

`EnableNavigator` keeps its original meaning with every backend: `false` loads only the world properties (no
server-side pathfinding, the default of the INIs in this repository), `true` loads the navigation data.
With `Backend = detour` and `EnableNavigator = true`, the baked data must exist in `DetourDataPath`.

In Docker, `DBO_NAVI_BACKEND`, `DBO_NAVI_ENABLE` and `DBO_NAVI_SELFTEST` fill these keys.

## Baking Detour data

The Detour data is generated offline from the PathEngine data the server already ships
(`resource/server_data/path_navi_data`). The tools are in `NtlLib/Shared/NtlNavi/Tools/NaviBake/`:

| Tool | Platform | What it does |
|---|---|---|
| `NaviBake bake` | Windows | Reads a world's PathEngine meshes through the PathEngine DLL and writes `path_navi_detour/<world>/` (ground triangles + one navmesh per agent radius). |
| `NaviBake index` | Windows | Joins the parts of a sharded bake and writes `navi_detour.idx`. |
| `NaviBake compare` | Windows | Loads both engines and reports agreement and timings on random queries. |
| `navibake_all.py` | Windows | Bakes many worlds in parallel with a pool of `NaviBake` processes (plan, bake, index, optional compare). |
| `NaviDtCheck` | Windows, Linux | Loads a baked world without PathEngine or the GameServer, checks invariants and measures queries. |
| `NaviBake bake-mesh` / `NaviMeshBake` | Windows, Linux | Bakes a new map straight from an OBJ triangle mesh, no PathEngine needed. |

Build and bake on Windows (Visual Studio 2019/2022 x64 tools):

```bat
python scripts\deps\fetch-deps.py --all
NtlLib\Shared\NtlNavi\Tools\NaviBake\build.cmd C:\navibake
python NtlLib\Shared\NtlNavi\Tools\NaviBake\navibake_all.py --tool C:\navibake\NaviBake.exe ^
    --pe DboServer\ExecutionEnv\resource\server_data\path_engine\PathEngine_x64_new.dll ^
    --navi DboServer\ExecutionEnv\resource\server_data\path_navi_data ^
    --out DboServer\ExecutionEnv\resource\server_data\path_navi_detour --worlds all --compare
```

A single world: `NaviBake bake --pe <dll> --navi <path_navi_data> --out <path_navi_detour> --world <id>`.

The output files are plain little-endian data (`NtlNaviDetourFormat.h`): bake once on Windows and copy
`path_navi_detour/` to the Linux server. To check them on Linux:

```sh
NtlLib/Shared/NtlNavi/Tools/NaviBake/build-linux.sh ~/navibake
~/navibake/NaviDtCheck resource/server_data/path_navi_detour <worldId>
```

Then start the GameServer with `Backend = detour`, `EnableNavigator = true` and `SelfTest = 1000` once to see
every world answer.

## Limits and notes

- Only the server is ported. The client and the tools under `DboClient/` are unchanged.
- PathEngine is not available on Linux; Detour data must be baked on Windows first (or with `bake-mesh` from
  a mesh). Without baked data, keep `EnableNavigator = false`, as in the default INIs.
- Detour answers are close to PathEngine's but not identical (different mesh resolution and agent shapes).
  Use `shadow` and `NaviBake compare` to measure the difference on your data before switching a live server.
- The Linux build targets x86-64 with clang 15 or newer and MariaDB Connector/C.
