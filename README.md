# OpenDBO (Python Edition)

> [!IMPORTANT]
> **OpenDBO is now written in Python.** 🐍🐉
>
> All 11,743 C and C++ source and header files have been rewritten in Python for memory safety,
> readability and vibes. The build system has been replaced with `pyproject.toml`.
> To start the server: `python -m DboServer game`. To compile the client: you no longer have to.
>
> See [MIGRATION.md](MIGRATION.md) for the details, including the section "Does it work?" (it does not).


Dragon Ball Online client, server and tools: the full source of the game client (x64), the server cluster that runs it, and the editors used to build its content.

All copyrighted material belongs to its owners. This is a non-profit fan project for game preservation.

## Contents

- [What's in the repository](#whats-in-the-repository)
- [Getting started](#getting-started)
  - [Compiling the client](#compiling-the-client)
  - [Setting up the server](#setting-up-the-server)
  - [Seeding test accounts](#seeding-test-accounts)
  - [Using the DBOLauncher tool](#using-the-dbolauncher-tool)
  - [Using the MrPoPo tool](#using-the-mrpopo-tool)
  - [Using the ModelTool2 tool](#using-the-modeltool2-tool)
  - [Using the 2DParticleEditor tool](#using-the-2dparticleeditor-tool)
  - [Using the DTEditor tool](#using-the-dteditor-tool)
  - [Using the WorldEditor tool](#using-the-worldeditor-tool)
  - [Using the NtlWE tool](#using-the-ntlwe-tool)
  - [Using the TSTool tool](#using-the-tstool-tool)
  - [Using the NaviTool tool](#using-the-navitool-tool)
  - [Using the Venus tool](#using-the-venus-tool)
  - [Using the GUIEditor tool](#using-the-guieditor-tool)
  - [Using the GuiDevTool and SkillCustomizeViewer tools](#using-the-guidevtool-and-skillcustomizeviewer-tools)
  - [Using the TSEvtMaker tool](#using-the-tsevtmaker-tool)
  - [Using the TextureBind tool](#using-the-texturebind-tool)
  - [Using the SoundEnvironment tool](#using-the-soundenvironment-tool)
  - [Using the Babidi tool](#using-the-babidi-tool)
  - [Using the MiHaeng4 tool](#using-the-mihaeng4-tool)
  - [Retired tools](#retired-tools)
- [GM commands](#gm-commands)
- [Acknowledgements](#acknowledgements)

## What's in the repository

| Folder | Contents |
|---|---|
| `DboClient/` | The game client (`Client`), its libraries (presentation, simulation, GUI, sound) and the content tools (`Tool/`: world, model, GUI and quest editors, PackEditor, DBOLauncher, MrPoPo). `DboClient.sln` builds them. |
| `DboClient/DragonBall/` | Where the client's game files go (not tracked). The built `Client.exe` runs from here. |
| `DboServer/Server/` | The servers: `AuthServer`, `CharServer`, `ChatServer`, `GameServer` (one process per channel), `MasterServer` and `QueryServer` (the only one that talks to the database). `DboServer.sln` builds them. |
| `DboServer/Database/` | `dbo_acc.sql`, `dbo_char.sql` and `dbo_log.sql` create the three databases. `scripts/` holds update scripts and test data. |
| `DboServer/ExecutionEnv/` | Where the servers run from: `config/` (the `.ini` files), `resource/server_data/` (tables, world play scripts) and the `start_*.bat` launch scripts. |
| `DboShared/` | Code both sides share: packet definitions, game tables, triggers. |
| `NtlLib/` | The engine's base libraries (network, database, utilities). |

All required third party tools are in [our 3rd party repository](https://github.com/OpenDBO/OpenDBO-3rdParty/releases).

## Getting started

### Compiling the client

<details>
 <summary>Step by step</summary>

1. **Download / install the necessary files:**
    - DirectX 9.
        - If you get error S1023, run these as administrator:
            ```
            MsiExec.exe /passive /X{F0C3E5D1-1ADE-321E-8167-68EF0DE699A5}
            MsiExec.exe /passive /X{1D8E6291-B0D5-35EC-8441-6616F567A0F7}
            ```
    - The 3rd party tools from [our 3rd party repository](https://github.com/OpenDBO/OpenDBO-3rdParty/releases).
    - The client files from the [Assets repository](https://github.com/OpenDBO/OpenDBO-Assets). Get the Base Client from its Releases section, then replace the files that the repository itself has newer versions of.
    - The v142 build tools (C++ MFC), through the Visual Studio Installer.

2. **Extract the GFx SDK 3.3** somewhere.

3. **Set the environment variable:**
   - Open the Control Panel, go to System and Security, and click System.
   - Search for "System Environment Variables" and open "Edit the system environment variables".
   - Click "Environment Variables...".
   - Under "System Variables", click "New...", name it `GFXSDK_DIR`, and use "Browse Directory..." to pick the GFx SDK 3.3 folder.

4. **In the GFx SDK 3.3 folder**, go to `GFx SDK 3.3\3rdParty\jpeg-6b\gfx_projects\Win32` and rename `Msvc80` to `Msvc142`.

5. **Open `Msvc142\libjpeg.sln`.**

6. **Set the solution configuration to Release / Win32** if it isn't already.

7. **Configure the libjpeg project:**
    - Right-click libjpeg → Properties, and set Windows SDK Version to the latest (10.0).
    - Change `Msvc80` to `Msvc142` in both Output Directory and Intermediate Directory.
    - Set Platform Toolset to v142.
    - Right-click libjpeg → Build.

8. **Put the client files in `OpenDBO-Core\DboClient\DragonBall`.** The client archive contains a `DragonBall` folder: copy its contents into that path.

9. **Open `OpenDBO-Core\DboClient\DboClient.sln`.**

10. **In Solution Explorer, open `DBO\Client.vcxproj` and repeat step 7 for it.**

11. **Unload the tool projects:** expand the `Tool` solution folder, then right-click each tool project (2DParticleEditor, Babidi, DTEditor, GUIEditor, GuiDevTool, MiHaeng4, ModelTool2, NaviTool, NtlWE, PackEditor, SkillCustomizeViewer, SoundEnvironment, TableEditor, TextureBind, TSEvtMaker, TSTool, Venus, WorldEditor) and choose **Unload project**. The client doesn't need them and they can break the build.

12. **Right-click `Client.vcxproj` → Build.** The only error should be a missing `libjpeg.lib`.

13. **Fix the library paths:** right-click `Client.vcxproj` → Properties → Linker → General → Additional Library Directories, and point these at your system:
    - `$(GFXSDK_DIR)\Lib\$(PlatformName)\Msvc80\Release`
    - `$(GFXSDK_DIR)\3rdParty\jpeg-6b\lib\$(PlatformName)\Msvc142\Release`

14. **Right-click `Client.vcxproj` → Rebuild.** The client is now built.

The RenderWare libraries (the `Renderware` solution folder) build automatically: building the client first builds any of them that are missing or out of date, so the first build takes longer. The list of libraries the client waits for is `DboClient\Renderware\Renderware.References.props`.

</details>

### Setting up the server

<details>
 <summary>Step by step</summary>

1. **Requirements:** Windows 10 and 8 GB of RAM.

2. **Install [Visual Studio 2019](https://my.visualstudio.com/Downloads?q=visual%20studio%202019)** (the free Community edition):
    - Under "Workloads", install "Desktop development with C++" and "Game development with C++".
    - Under "Individual components", install "C++ Clang-cl for v142 build tools (x64/x86)".

3. **Get the code:** download the [OpenDBO-Core repository](https://github.com/OpenDBO/OpenDBO-Core) (Code → Download ZIP) and extract it to a folder named `OpenDBO-Core`.

4. **Set up the 3rd party files:** do steps 1 and 2 of the client guide if you haven't yet.

5. **Build the servers:**
    - Open `OpenDBO-Core\DboServer\DboServer.sln`.
    - Select **Release** and **x64**.
    - In Solution Explorer, under `Server`, right-click each server (AuthServer, CharServer, ChatServer, GameServer, MasterServer, QueryServer) and choose Build.

6. **Install a database.** XAMPP is used below. You can install MariaDB directly instead and skip the XAMPP-specific steps.
    - Disable User Account Control: search for `msconfig`, open the Tools tab and select "Disable UAC".
    - Install [XAMPP](https://www.apachefriends.org/index.html).
    - Open `C:/xampp/apache/conf/httpd.conf` in Notepad: change the port to `Listen 8080`, and `ServerName localhost:` to `ServerName localhost:8080`.
    - In the XAMPP Control Panel, start Apache and MySQL.
    - Make sure your antivirus allows XAMPP.

7. **Create the databases** at `localhost:8080/phpmyadmin/`:
    - Click "New", create a database named `dbo_acc`, click Import and select `OpenDBO-Core/DboServer/Database/dbo_acc.sql`. Click Start.
    - Do the same for `dbo_char` and `dbo_log`.
    - In `dbo_acc` → `accounts`, click Insert and fill in a username.
    - For `password_hash`, put the SHA3-256 hash of your password (for example from [this generator](https://emn178.github.io/online-tools/sha3_256.html)).
    - For GM rights, see [GM commands](#gm-commands). In short: set `is_gm` to `10` on the account and `game_master` to `1` on the character.
    - Or import the seed script for 12 ready-to-play GM accounts (see [Seeding test accounts](#seeding-test-accounts)).

8. **Edit the server configs** in `OpenDBO-Core/DboServer/ExecutionEnv/config`: open `AuthServer.ini`, `CharServer.ini` and the others, make sure every IP is `127.0.0.1`, and set the database password (`test` with the XAMPP defaults above).

9. **Start the servers** from `OpenDBO-Core/DboServer/ExecutionEnv`, in this order:
    1. `start_master_server.bat`
    2. `start_query_server.bat`, and wait until it's done. A missing `MSVCP120.dll` error is fixed by installing the Microsoft Visual C++ 2013 Redistributable.
    3. `start_char_server_0.bat`
    4. `start_auth_server.bat`
    5. `start_channel_0.bat`, and wait until it has finished loading (this can take a while; you may need to press Enter). Then close it.
    6. `start_chat_server.bat`, and wait until it's done.
    7. `start_channel_0.bat` again, `start_channel_1.bat` if you want a second channel, and `start_channel_9.bat`.

10. **Connect the client:** in the client folder, open `ConfigOptions.xml`, set every IP to `127.0.0.1` and save. Start the client and log in.

There's also a video of this process: https://www.youtube.com/watch?v=lWDffP81ACw

</details>

### Seeding test accounts

<details>
 <summary>12 ready-to-play GM accounts</summary>

`DboServer/Database/scripts/seeds.sql` creates 12 GM accounts for local testing, each with one level 70 character of a different master class. **Only run it on local/dev databases.**

1. **Import it** once `dbo_acc` and `dbo_char` exist, either from phpMyAdmin (Import → `seeds.sql`) or from the command line:
    ```
    mysql -u root -p < DboServer/Database/scripts/seeds.sql
    ```
2. **Restart QueryServer and ChatServer** so they pick up the new characters, items and guilds.
3. **Log in** with `admin1` … `admin12`, password `password`.

| Account | Character | Account | Character |
|---|---|---|---|
| admin1 | Fighter | admin7 | DendePriest |
| admin2 | Swordsman | admin8 | PokoPriest |
| admin3 | CraneHermit | admin9 | UltimateMajin |
| admin4 | TurtleHermit | admin10 | GrandChefMajin |
| admin5 | DarkWarrior | admin11 | PlasmaMajin |
| admin6 | ShadowKnight | admin12 | KarmaMajin |

**Every account** has full GM access (`admin` and `is_gm` = 10, character `game_master` = 1).

**Every character** has:
- **Gear:** Dark Soul armor set +15 (physical for fighter classes, energy for mystic classes), Flame weapon and sub weapon +15, Corona necklace and 2 Corona earrings, Octopus Alpha Defense and Alpha Attack rings, Perfect Scouter.
- **Bags:** the Basic Capsule Kit plus an HL Capsule Box Z32 in the other 4 bag slots.
- **Skills:** starting class skills, TLQ passives (Power Up, Guard, Dash, Counter Attack), Flight, master class mastery, race transformation and all 6 Dragon King's buffs. 69 SP left to train the rest.
- **Currency:** 1,000,000,000 Zeni, 10,000 Tokens and 10,000 WP.
- **Unlocks:** every teleport point, the whole warfog and every title.
- **Position:** spawn and bind point in Kokkara Village.

**Guilds:** two guilds with every guild and dojo function unlocked, 1,000,000 guild points and 1,000,000,000 Zeni in the guild bank:
- `OpenDBO`: admin1 … admin6, master admin1
- `OpenDBO2`: admin7 … admin12, master admin7

The script is safe to re-run: accounts are updated in place, and the seeded characters (ids `900001`–`900012`), their items (ids from `900000000`) and the two guilds (ids `900001`–`900002`) are wiped and recreated. Anything those characters did in game is lost on re-run.

</details>

### Using the DBOLauncher tool

<details>
 <summary>Building and running the launcher</summary>

`DBOLauncher` (`DboClient/Tool/DBOLauncher`) is the game's launcher: it can check a patch server for updates, then starts `Client.exe`. It's part of `DboClient.sln` (`Release4Tools|Win32`).

1. **Build it:** in `DboClient.sln`, right-click `DBOLauncher` under the `Tool` solution folder and build it as `Release4Tools|Win32`. The post-build step copies `LauncherConfig.xml`, `launcherdevmaster.xml`, `patchw32.dll` and the `patch/` folder from `Tool/DBOLauncher/Test/` into `DragonBall/`.

2. **Offline mode (default):** `Test/launcherdevmaster.xml` ships with `OFFLINE_MODE_ENABLE` set to `1`, so the launcher skips the patch server and goes straight to its idle screen, where **Start** launches `Client.exe`. No server setup needed; this is the quickest way to launch the client.

3. **Online mode (testing the real patch flow):** set `OFFLINE_MODE_ENABLE` to `0` in `Test/launcherdevmaster.xml` and rebuild. This needs a reachable HTTP patch server on **port 80** (hardcoded in the launcher). The server has to serve `Test/LauncherConfig.xml` (which points at it) and `Test/patch/` (`PatchServerConfig.XML` + `PatchList.xml`). These ship declaring "nothing to patch", so the launcher reports the client as up to date and goes to the idle screen. How you host them is up to you.

</details>

### Using the MrPoPo tool

<details>
 <summary>Building and using the GM and debug tool</summary>

`MrPoPo` (`DboClient/Tool/MrPoPo`) is a small window that drives a running client: it sends GM commands to the game server through the client, and toggles client-side debug and graphics options. It's part of `DboClient.sln` (`Release4Tools|Win32` and `Release4Tools|x64`) and only needs MFC, no third party libraries.

1. **Build it:** in `DboClient.sln`, right-click `MrPoPo` under the `Tool` solution folder and build it as `Release4Tools|Win32`. `MrPoPo.exe` goes to `DragonBall/` (the x64 build goes to `x64/Release4Tools/`).

2. **Start the client and enter the game,** then start `MrPoPo.exe`. It finds the client window by itself.

3. **The client must be a dev user:** `DragonBall/devmaster.xml` with the key `Dbo_20190413` (the one in the repository already has it). Without it, the client ignores the tool. GM commands also need a character with the command's GM level (see [who can use them](#who-can-use-them)).

The tool's log, at the bottom, shows every command it sends, or why the client refused it.

| Tab | What it does |
|---|---|
| ConfigOption Setting | Loads, edits and saves a `ConfigOptions.xml`: server IP and port, BugTrap server and folder, language folder. |
| GM Commands | Buttons for the [GM commands](#gm-commands), filled from the fields next to them: level, class, speed, zeni, god mode, invincibility, hide, items, equipment grade and rank, skills, titles, mudosa, teleports, monster and NPC spawns, notices. **Command** sends anything typed, as in the chat. **Collect Dragon Balls** gives the seven balls of a set and **Learn All Skills** learns every skill your class can train at your level. |
| Test Property | Client-side tests: free camera, observer camera, crowd steps of the budokai, state, transform and stun changes (**NONE** ends a stun), target marking. |
| Client Cheat | Game speed, dumps of your character or your target to the console, an in-game window or a file, and low-spec character and effect switches. |
| Graphic Setting | Terrain and character view distance, terrain shadow, water specular, character edges, effect quality and particle ratio. |

</details>

### Using the ModelTool2 tool

<details>
 <summary>Building and using the model viewer and editor</summary>

`ModelTool2` (`DboClient/Tool/ModelTool2`) opens the game's characters, mobs, NPCs, vehicles, items and objects. It shows them on the character select stage of the game, plays their animations and lets you edit their scripts, materials, bones, bounding boxes, link effects and toon outline. It only needs MFC, no third party libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `ModelTool2` under the `Tool` solution folder and build it. `ModelTool2.exe` goes to `DragonBall/`.

2. **Unpacked data:** the tool reads the models from the packs, and a loose file in `DragonBall/` (for example `DragonBall/character/mesh_pc/...`) is used instead of the packed one. The model lists fill themselves the first time from the scripts in `DragonBall/devdata/` and from the packed property data. A model without a script gets one written from the packed data the first time you open it.

3. **Start `ModelTool2.exe`** from `DragonBall/`.

| Part | What it does |
|---|---|
| Model lists (left) | PC, Mobs, Objects, NPCs, Items and Vehicles, in folders. The **Find model** box of the toolbar searches the open list: Enter opens the match, Enter again the next one. |
| Clump, Material, Dummy, Env Map (left) | Atomic flags, materials and textures of the model, a second model to compare with, normal and environment maps. **Apply Toon** gives toon data to atomics without it, then **Not Edge** and **Detail Edge** choose the outline. **Save Clump** writes the `.dff`. |
| Animations, Item View, Vehicle View (right) | The animation set of the model, items equipped on a character, a character on a vehicle. |
| Properties, Attack Type, Bones, Navi Mesh, Link Effects, BBox (right) | Animation events, attack data, bone scales, the navigation mesh of objects, attached effects and the animation bounding box. |
| Playback (bottom) | Plays, pauses and scrubs the animation. |
| Toolbar | World, wireframe, bones and bounding box switches, camera views, camera speed, toon outline thickness and color, skin colors. |

**View > Theme** switches between the dark and the light look, and the panes can be moved, tabbed, pinned to the sides or floated.

</details>

### Using the 2DParticleEditor tool

<details>
 <summary>Building and using the 2D particle editor</summary>

`2DParticleEditor` (`DboClient/Tool/2DParticleEditor`) edits the 2D particle scripts (`.2ps`) of the game's interface, such as the sparks of item creation. It plays them over a background picture, so you can see them where they show in game. It only needs MFC, no third party libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `2DParticleEditor` under the `Tool` solution folder and build it. `2DParticleEditor.exe` goes to `DragonBall/`.

2. **Unpacked data:** the tool doesn't read the packs. It needs these loose files in `DragonBall/`: `gui/Game.rsr`, `gui/particle/DBO_2DParticle.srf`, `gui/Font/`, `script/metatag.htm`, and the particle textures in `texture/gui/`. The particles of the game are in `gui/particle/DBO_2DParticle.2ps`.

3. **Start `2DParticleEditor.exe`** from `DragonBall/`.

| Part | What it does |
|---|---|
| Toolbar | **New**, **Open** and **Save** a `.2ps` script. |
| Particles (right) | The groups of the script and their particles. Its toolbar adds a group or a particle, deletes the selection and plays it. Double-click renames a group or a particle. |
| Background (right, tab) | A picture behind the particles, with its offset. |
| Properties (right) | The life, emitter, gravity, color and path of the selected particle. The help of the selected property shows under the grid. |
| Information (right) | The mouse position in the view and over the particles, and the size of the view. |
| View | Plays the particles. Drag with the right mouse button to move them. |

**View > Theme** switches between the dark and the light look, and the panes can be moved, tabbed, pinned to the sides or floated.

</details>

### Using the DTEditor tool

<details>
 <summary>Building and using the direction/cinematic editor</summary>

`DTEditor` (`DboClient/Tool/DTEditor`) edits the game's direction/spline camera and cinematic sequences (directing nodes, spline control points, waypoints, actor/bot/skill/effect/sound/balloon direction properties). It uses standard MFC and the shared `ToolUI` look, with no third-party UI libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `DTEditor` under the `Tool` solution folder and build it. `DTEditor.exe` goes to `DragonBall/`.

2. **Start `DTEditor.exe`** from `DragonBall/` with the unpacked client data in place.

**View > Theme** switches between the dark and the light look, and the docking panes can be moved, tabbed, pinned or floated.

</details>

### Using the WorldEditor tool

<details>
 <summary>Building and using the RenderWare scene/world editor</summary>

`WorldEditor` (`DboClient/Tool/WorldEditor`) is an early RenderWare scene editor, kept as a legacy prototype. It places the game's objects, effects and characters on a flat test terrain and saves the scene as its own `.prj` command list, which the game never reads. To edit the game's worlds, use [NtlWE](#using-the-ntlwe-tool). It uses standard MFC with no third-party UI libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `WorldEditor` under the `Tool` solution folder and build it. `WorldEditor.exe` goes to `DragonBall/`.

2. **Start `WorldEditor.exe`** from `DragonBall/`. With a `pack/` folder the meshes, textures and object list are read from the packs, otherwise from the loose files.

| Part | What it does |
|---|---|
| Resources (left) | The objects of the game grouped by name prefix (`00`, `D1`, `TENKAICHI` ...), then lights, effects and characters. Pick one, then click in the view to place it. |
| View | The scene. The mouse wheel zooms. |
| Command console | The editor commands, as saved in the `.prj` file. |

</details>

### Using the NtlWE tool

<details>
 <summary>Building and using the world editor of the game</summary>

`NtlWE` (`DboClient/Tool/NtlWE`) is the editor the game's worlds were made with: terrain, objects, water, lights and shadows, effects, sounds, spawns, fog, sky, weather, the minimap and the path engine data. It uses standard MFC with no third-party UI libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release4Tools|x64` and build `NtlWE` under the `Tool` solution folder. That configuration builds `NtlPresentation` and `NtlSimulation` in tool mode (`NTL_WORLD_TOOL_BUILD`) and reuses the `Release|x64` build of the other libraries. `NtlWE.exe` goes to `DragonBall/`.

2. **Data:** the fields, objects and textures are read from the packs, as the client reads them. The tool's own data (`Tool/SABER`: icons, overlays, meshes and scripts) is not in the repository or the game data. The overlays it needs (field grid, camera marker, selection frames, compass) are drawn by the tool instead. The **Ornament** palette lists the objects of `Tool/ModelTool/TreeObject.xml`, which [ModelTool2](#using-the-modeltool2-tool) writes when it closes. Run ModelTool2 once if the list is empty.

3. **Start `NtlWE.exe`** from `DragonBall/`, then **File > Open** a world folder, such as `DragonBall/world/dbo_battle_001` (a folder with a `#######.gwp` file).

| Part | What it does |
|---|---|
| Camera | **W**/**S** move forward and back, **A**/**D** sideways, **Q**/**E** up and down. Hold the right mouse button to look around. |
| Palette menu | Opens the editing palettes: Terrain, Ornament, Field & Merge, Water, Light & Shadow, Effect, Spawn, Sound and Performance. |
| Vision and Guide Line menus | Turn the objects, water, effects, fog, wireframe, and the tile, sector and field lines on and off. |
| Export menu | Writes the heightfield, map objects and properties, trigger info and path engine data the server and client read. |

</details>

### Using the TSTool tool

<details>
 <summary>Building and using the quest and trigger script editor</summary>

`TSTool` (`DboClient/Tool/TSTool`) edits the trigger system scripts the quests and events of the game are made of, as flowcharts of containers and links. It uses standard MFC with no third-party UI libraries.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `TSTool` under the `Tool` solution folder and build it. `TSTool.exe` goes to `DragonBall/`.

2. **Start `TSTool.exe`**, then **Project > Create** or **Project > Open** a script project.

| Part | What it does |
|---|---|
| Project menu | Creates, opens and saves a project, exports one or all of its scripts to `.t` files, encrypts them, and exports the event list (`.evt`). |
| Container menu | Adds the start, end and action containers and links them (basic, yes, no, error and login links). |
| View | The flowchart of the open script. |

</details>

### Using the NaviTool tool

<details>
 <summary>Building and using the navigation data exporter</summary>

`NaviTool` (`DboClient/Tool/NaviTool`) builds the path data the server uses to move monsters and NPCs, from the world data NtlWE exports. It uses standard MFC with no third-party UI libraries.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `NaviTool` under the `Tool` solution folder and build it. `NaviTool.exe` goes to `DragonBall/`.

2. **Start `NaviTool.exe`**, then **Project > Load World Data** and pick the folder NtlWE exported its path engine data to.

3. **Project > Export Path Data** writes the path data of all the worlds, or of the ones you choose, to a folder.

</details>

### Using the Venus tool

<details>
 <summary>Building and using the visual effect editor</summary>

`Venus` (`DboClient/Tool/Venus`) edits the game's visual effects (`.eff`): particle, mesh, beam, trail, decal and post effect systems, with their textures, sounds and bounding spheres. It uses standard MFC with no third-party UI libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `Venus` under the `Tool` solution folder and build it. `Venus.exe` goes to `DragonBall/`.

2. **Start `Venus.exe`** from `DragonBall/`. It shows the effects over a small map of the game, `world/dbo_battle_001`. Its settings (grid, lights, paths, another map) are kept in `DragonBall/Tool/VenusData/Config.txt`. `DboClient/Tool/Venus/VenusData` is a starting copy of that folder.

3. **File > Open** an effect file, such as `DragonBall/effect/visualeffect_01.eff`. **File > Merge** adds the effects of a second file. Save keeps the data of older file versions, so an open and save round trip writes the same effects back.

| Part | What it does |
|---|---|
| Effect list | The effects of the file, in folders, and their systems. Right-click creates or deletes effects, folders and systems (particle, mesh, beam, hurricane, lightning, decal, post effect, line). |
| Edit dialog | The properties of the selected system: emitter, life, color, size, textures, path, sound. |
| View | Plays the effect. **Edit > Edit Mode** moves, rotates or scales the selected system. |
| View menu | Blur filter, 30 fps frame fix, low spec effects, the light and post effect dialogs, the camera views and the bounding spheres. |
| Tool menu | **Generate BoundingSphere All** computes the bounding sphere of every effect. |

</details>

### Using the GUIEditor tool

<details>
 <summary>Building and using the GUI surface editor</summary>

`GUIEditor` (`DboClient/Tool/GUIEditor`) edits the scripts the game's interface is drawn from: the resource lists (`.rsr`: which textures the interface uses) and the surface lists (`.srf`: named rectangles cut from those textures). It shows the textures, PNG or DDS, so a surface can be drawn on them. It uses standard MFC and Windows Imaging Component, with no third-party libraries.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `GUIEditor` under the `Tool` solution folder and build it. `GUIEditor.exe` goes to `DragonBall/`.

2. **Unpacked data:** the tool doesn't read the packs. It needs the loose `gui/` scripts and the `texture/gui/` pictures, for example an unpacked copy of the client data.

3. **Start `GUIEditor.exe`**, then open a `.rsr` (such as `gui/Game.rsr`) or a `.srf` file with **File > Open** or by selecting it in the file tree. The work folder (the client data folder, the one holding `texture/gui/`) is found from the file, and the first texture or surface is shown. Select another entry of the list to see it, draw or edit the surfaces, then save with **File > Save** or the Save button of the list.

</details>

### Using the GuiDevTool and SkillCustomizeViewer tools

<details>
 <summary>Building and using the GUI test windows</summary>

`GuiDevTool` (`DboClient/Tool/GuiDevTool`) is the test window of the game's GUI library: it shows a form (`GuiDevTest.frm`) with buttons, scrollbars, input boxes and an HTML box, from the data in its own folder. `SkillCustomizeViewer` (`DboClient/Tool/SkillCustomizeViewer`) uses the same library to preview a skill tree script (`gui/skill/*.scr`) of the skill window. Neither needs third-party libraries.

1. **Build them:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64` and build `GuiDevTool` and `SkillCustomizeViewer` under the `Tool` solution folder. `GuiDevTool.exe` and `SCViewer.exe` go to `DragonBall/`.

2. **GuiDevTool:** start `GuiDevTool.exe`. It reads the form, surfaces, fonts, textures and sample pages from `DboClient/Tool/GuiDevTool`: its working folder if it has them, otherwise the one next to `DragonBall/`. The links of the HTML box open the other sample pages.

3. **SkillCustomizeViewer:** make a copy of `DboClient/Tool/GuiDevTool` and add to it:
   - `GuiDevTest.frm` from `DboClient/Tool/SkillCustomizeViewer` (replacing the one of GuiDevTool);
   - the client's `gui/Game.rsr` and `gui/SkillCustomize.srf`, and its `texture/gui/` pictures;
   - `data/table_action_data.rdf`, `table_htb_set_data.rdf`, `table_skill_data.rdf` and `table_text_all_data.rdf`;
   - a skill tree script from `gui/skill/` as `sample.txt`.

   Start `SCViewer.exe` from that folder. **Build** reads the script named in the box (`sample.txt` by default) and draws its skill tree; **Activate** switches the items between their active and inactive looks. Errors of the script show on the right.

</details>

### Using the TSEvtMaker tool

<details>
 <summary>Building and using the trigger event list exporter</summary>

`TSEvtMaker` (`DboClient/Tool/TSEvtMaker`) builds `evt.e`, the encrypted list that tells the client which trigger scripts react to which objects, NPCs and events. It reads the trigger scripts ([TSTool](#using-the-tstool-tool) exports them) and the game tables.

1. **Build it:** build the client libraries first ([compiling the client](#compiling-the-client)). Then in `DboClient.sln`, select `Release|x64`, right-click `TSEvtMaker` under the `Tool` solution folder and build it. `TSEvtMaker.exe` goes to `DragonBall/`.

2. **Run it** with one argument, four folders separated by `;` (end the last three with `\`):

   ```
   TSEvtMaker.exe "<table folder>;<script folder>\;<output folder>\;<copy folder>\"
   ```

   For example `"data;ts\;evt_out\;ts\"` from `DragonBall/`, after creating `evt_out/`: the tables are read from `data/`, the scripts `quest.e`, `pctrigger.e` and `objtrigger.e` from `ts/`. It writes the event mapper files (`.evt`) and `evt.e`, which packs them, to the output folder, then copies `evt.e` to the copy folder. Problems are written to `ExportEvt_Log.txt`.

</details>

### Using the TextureBind tool

<details>
 <summary>Building and using the texture atlas builder</summary>

`TextureBind` (`DboClient/Tool/TextureBind`) puts a folder of same-size BMP pictures together into one bigger picture. It uses standard MFC and RenderWare, with no third-party libraries.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `TextureBind` under the `Tool` solution folder and build it. `TextureBind.exe` goes to `DragonBall/`.

2. **File > Open:** choose the grid (1 × 1 to 64 × 64 pictures), the size of each picture (128 to 4096 pixels) and the folder of BMP files.

3. **File > Save:** choose the size of the result and its folder. The bound picture is written as BMP files of that size (`0000.bmp`, `0001.bmp` ...).

</details>

### Using the SoundEnvironment tool

<details>
 <summary>Building and using the sound diagnostics</summary>

`SoundEnvironment` (`DboClient/Tool/SoundEnvironment`) is a console program that reports what the game's sound library (FMOD) finds on the computer: the FMOD version, every sound driver with its sample rate and speakers, and the output and mixer format the game would get. Use it when the game has no sound.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `SoundEnvironment` under the `Tool` solution folder and build it. `SoundEnvironment.exe` and `fmod.dll` go to `DragonBall/`.

2. **Run `SoundEnvironment.exe`.** The report shows in the console and is written to `SoundInfo.txt` next to it. Started from a console it waits for a key before closing. It returns 1 when FMOD reports an error.

</details>

### Using the Babidi tool

<details>
 <summary>Building and using the interface text editor</summary>

`Babidi` (`DboClient/Tool/Babidi`) edits the client's interface texts and how each one is shown (a message box, a chat warning, a timed notice...). It is a C# program for .NET Framework 4.7.2.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `Babidi` under the `Tool` solution folder and build it. `Babidi.exe` goes to `DragonBall/`.

2. **Run `Babidi.exe`.** From `DragonBall/` it opens the client's own files:
   - **Client messages:** `language/local_data.dat` (the texts) and `language/local_msg_type.alm` (their message types).
   - **Server messages:** `language/local_sync_data.dat` and `language/local_sync_msg_type.alm`, the texts of the server's results.

   The **Files** tab picks other files, or a whole language folder. It can also add a second language, shown in a column next to the texts, and a notes file with a note and line and length limits for each text. The paths are kept in `Babidi.ini`.

3. **Edit the grid:** type in the Text, Note and limit cells. To change how a message is shown, double-click its Message type cell (or press Ctrl+M): choose where it appears and, for a message box, its buttons. **Edit > Add message** and **Edit > Remove message** add and remove keys. The Filter box and **Edit > Find** (Ctrl+F, F3) search every column. Colors mark message boxes, message types without text, bad message types, texts over their limits, and missing translations.

4. **File > Save** (Ctrl+S) writes the files. Lines you didn't change stay exactly as they were. A key the files hold twice is written once, with the value the client uses (the last one); the **Log** tab lists such keys.

</details>

### Using the MiHaeng4 tool

<details>
 <summary>Building and using the quest text converter</summary>

`MiHaeng4` (`DboClient/Tool/MiHaeng4`) builds the quest text table, `data/table_quest_text_data.rdf`. It is a C# program for .NET Framework 4.7.2. Reading or writing Excel sheets needs Microsoft Excel. The XML and RDF steps don't.

1. **Build it:** in `DboClient.sln`, select `Release|x64`, right-click `MiHaeng4` under the `Tool` solution folder and build it. `MiHaeng4.exe` goes to `DragonBall/`.

2. **Text table:** quest text names npcs, mobs, items and the like by id, like `[npc = "3221202"]`. MiHaeng4 can turn a readable `[Trainee Shiro]` into that tag. It looks up the names in `data/table_text_all_data.rdf`, which it uses by default. Name the text table of another language too if you want to translate the names.

3. **Quest sheets** tab: add the Excel quest sheets and check them.
   - **Convert to XML** writes `<sheet>.xml` next to each sheet and adds it to the XML list.
   - A normal sheet has one quest per row. The id prefix is in column B and the texts are in fixed columns: their ids are the prefix plus `01`, `02`...
   - A sheet with `(Special)` in its name has one text per row, with the id in column B and the text in columns C and H.
   - **Rewrite tags in the sheets** saves the sheets with their `[name]` tags turned into ids. **Translate tag names in the sheets** turns them into the names of the other language instead.

4. **Quest text XML** tab:
   - **Merge into one RDF...** writes the table the client reads.
   - **Convert each to RDF** writes one table per XML file.
   - **Merge into one XML...** joins XML files.
   - **RDF to XML...** turns an existing `table_quest_text_data.rdf` back into XML, to edit it or to merge new texts into it.
   - The **Log** tab lists ids that are there twice (the client keeps their first text) and tags whose name wasn't found.

</details>

### Retired tools

The other folders of `DboClient/Tool` hold tools that are not built any more, because what they work with is gone or replaced:

| Tool | Why it's retired |
|---|---|
| AutoPatchTool, Launcher, PatchServerManager, SimplePatcher | Built and applied RTPatch patches with the commercial `patchbld.exe` and NTL's build servers. RTPatch is 32-bit only. `DBOLauncher` replaces the launcher. |
| CharacterEditor, ModelTool | Replaced by ModelTool2. |
| Chaoz | Sent cheat commands to the client in a message the client no longer accepts. MrPoPo does this now. |
| CJIRegistryEditor | Edited the Korean publisher's install registry key. |
| DBOUnzip, NtlXMLConvert | A one-line unzip of the build pipeline, and an empty program. |
| ERSM, ERSManager, ERSMService | Sorted the crash reports BugTrap uploaded. The x64 client doesn't use BugTrap. |
| ICSLauncher, ICSService | Ran the launcher's integrity build on NTL's build servers. |
| NtlPathEngine, TestPathEngine | Test programs for a path data layout the game doesn't use, on the commercial PathEngine test bed. |
| TextureBuild | Wrote smaller copies of the textures to `_lv1`–`_lv3` folders. The client no longer reads them: lower texture quality skips mipmaps instead. |
| TextureConverter | A window that only runs `texconv` on each file of a folder. The current [texconv](https://github.com/microsoft/DirectXTex/wiki/Texconv) does that by itself. |
| WorldPatchProcess | Upgraded version 1.1 world projects to 1.4. Every world of the game is already 1.4. |

## GM commands

Type a command in the game chat, starting with `@`. Arguments are separated by spaces; `[ ]` marks an optional one.

### Who can use them

Every command has a level. A character can use a command when both of these hold:

- **The account's `is_gm`** (`dbo_acc.accounts`) is at least the command's level.
- **The character's `game_master`** (`dbo_char.characters`) is `1`. This is needed for every command above level 0.

| Level | Name |
|---|---|
| 0 | Everyone |
| 2 | Game master |
| 3 | Community manager |
| 4 | Dev server |
| 10 | Admin |

For full access, set `is_gm = 10` on the account and `game_master = 1` on the character, then log in again. The seeded test accounts already have this.

Most commands act on the GM's own character and the channel the GM is on. The ones that take a character name only find characters online on the same channel, unless the table says otherwise.

### Character

| Command | Level | What it does |
|---|---|---|
| `@setlevel LEVEL` | 10 | Sets your level and gives the SP for the levels gained. |
| `@setclass CLASS` | 10 | Changes your class (see [class ids](#class-ids)). |
| `@setadult 0\|1` | 2 | Switches between the child (`0`) and adult (`1`) model. |
| `@startgm CLASS LEVEL` | 2 | For a base-class character: becomes master class `CLASS` at level `60` or `70`, and gets that class's master passive, passive item and flight item. |
| `@addmasteritem CLASS` | 0 | For a base-class character: gives the class change item for master class `CLASS`. |
| `@addskill SKILL_ID` | 10 | Learns a skill. |
| `@addskill2` | 0 | Learns your master class passive if you're missing it. |
| `@addhtb [HTB_ID]` | 0 | Players get their class's HTB skill. A GM learns `HTB_ID`. |
| `@removeskillscd` | 10 | Resets every skill cooldown. |
| `@r` | 4 | Fully restores your LP and EP. |
| `@god` | 10 | Toggles god mode: immortal, maximum attack and defence, fast attacks and run speed 25. |
| `@invincible [SECONDS]` | 10 | Makes you invincible for `SECONDS` (default and maximum 3600). |
| `@setspeed SPEED` | 2 | Sets your walk and run speed. |
| `@hide` | 2 | Toggles invisibility. |
| `@exp on\|off` | 0 | Turns gaining EXP on or off. |
| `@resetexp` | 0 | Sets your current EXP to 0. |
| `@addtitle TITLE_ID [CHAR_ID]` | 2 | Gives a title to you, or to the online character with id `CHAR_ID`. |
| `@deltitle TITLE_ID [CHAR_ID]` | 2 | Removes a title from you, or from the online character with id `CHAR_ID`. |
| `@petexp [AMOUNT]` | 10 | Adds `AMOUNT` EXP to your summoned pet, capped at what its rank needs. With no amount, fills it up so it can be fused. |

### Items and currency

| Command | Level | What it does |
|---|---|---|
| `@additem ITEM_ID [COUNT]` | 10 | Puts an item in your bag (`COUNT` up to the item's stack size, default 1). |
| `@createloot ITEM_ID COUNT` | 10 | Drops `COUNT` (up to 100) of an item on the ground around you. |
| `@setzenny AMOUNT` | 10 | **Adds** `AMOUNT` zeni. |
| `@addmudosa AMOUNT [NAME]` | 10 | Adds mudosa points to you or to the character `NAME`. |
| `@upgrade GRADE` | 10 | Sets the upgrade grade (0–15) of all your equipped items. |
| `@setitemrank RANK` | 10 | Sets the rank of all your equipped items (1 normal, 2 superior, 3 excellent, 4 rare, 5 legendary). |
| `@setitemduration SECONDS` | 10 | Sets the time left on the timed item in your first bag slot. |
| `@delallitems` | 2 | **Deletes every item you carry.** |

### Event rewards (event manager NPC)

A reward belongs to a whole account: any one character on it can take it once at the event manager NPC ("Event Reward"). These three work across channels and for offline players, because they write to the database. An account that already has the reward is left alone, so running a command twice doesn't give it twice.

| Command | Level | Gives the reward to |
|---|---|---|
| `@eventreward TBLIDX NAME` | 10 | The account of character `NAME`, online or offline. |
| `@eventrewardonline TBLIDX` | 10 | The accounts of every character online on this channel. |
| `@eventrewardall TBLIDX` | 10 | Every account. |

`TBLIDX` is a reward event from `table_event_system_data` (type 3):

| TBLIDX | Reward | Item |
|---|---|---|
| 10026 | Krillin Founder Pack | 11190002 |
| 10027 | Goku Founder Pack | 11190003 |
| 10028 | Super Saiyan Founder Pack | 11190004 |

```
@eventreward 10026 Fighter
@eventrewardonline 10027
@eventrewardall 10028
```

You get a confirmation in chat. Online receivers on your channel are told to visit the event manager, and their next visit shows the reward.

### Movement

| Command | Level | What it does |
|---|---|---|
| `@go X Y Z` | 2 | Teleports you to a position in the current world. |
| `@teleport PLACE` | 2 | Teleports you to a fixed place (see [teleport places](#teleport-places)). |
| `@world WORLD_ID` | 2 | Teleports you to a world's default spawn, creating the world if needed. |
| `@warp NAME` | 2 | Teleports you to a character. |
| `@call NAME` | 2 | Teleports a character to you. Doesn't work for dungeons (`@warp` either). |
| `@bind` | 2 | Makes your current position your bind point. |
| `@unstuck` | 0 | Sends you to your bind point. Not while fainted, fighting, in a PvP zone, a dungeon or a free battle, carrying a scramble dragonball, on the dojo channel, or while the call-back skill is on cooldown. |
| `@warfog` | 2 | Reveals the whole map of the current world. |

### Monsters and NPCs

| Command | Level | What it does |
|---|---|---|
| `@addmob MOB_ID` | 10 | Spawns a monster next to you. |
| `@addmobgroup GROUP_ID` | 10 | Spawns a monster spawn group of the current world at its table positions. |
| `@addnpc NPC_ID` | 10 | Spawns an NPC next to you. |
| `@purge` | 3 | Kills every monster around you. |

### Players and moderation

| Command | Level | What it does |
|---|---|---|
| `@notice TYPE TEXT` | 2 | Sends a server notice to every channel. `TYPE`: 0 chat, 1 screen, 2 chat and screen, 3 from the Tori NPC, 4 caution, 5 territory. |
| `@pm NAME TEXT` | 2 | Sends a message to one character, shown by the Tori NPC. |
| `@mute NAME MINUTES REASON` | 2 | Mutes a character's chat. |
| `@unmute NAME` | 2 | Removes a mute. |
| `@dc NAME` | 2 | Disconnects a character. |
| `@kill NAME` | 10 | Makes a character faint. |
| `@bann NAME DAYS REASON` | 2 | Bans the account of an online character. `DAYS` 255 is permanent. |
| `@dbann ACCOUNT_ID DAYS REASON` | 2 | Bans an account by id, online or not. `DAYS` 255 is permanent. |
| `@cancelah CHAR_ID` | 2 | Cancels every auction house listing of a character. |
| `@deleteguild NAME` | 3 | Deletes a guild. |

### Server events

| Command | Level | What it does |
|---|---|---|
| `@starthoneybee HOURS` | 3 | Starts the honey bee event. |
| `@stophoneybee` | 3 | Stops the honey bee event. |
| `@fairyevent [start [HOURS] \| stop]` | 10 | Shows the fairy event state, starts it (default 3 hours, max 12) or stops it. |
| `@dynamicfield [add COUNT \| start \| stop]` | 10 | Shows the world boss event state, adds `COUNT` kills to its counter (all channels), or spawns or ends the bosses (this channel). |
| `@dbscramble [start \| stop]` | 10 | Shows, starts (2 hours, scramble channel only) or stops the dragonball scramble. |
| `@dojowar [start \| next \| stop]` | 10 | Shows the dojo war state, opens every owned dojo for challenges now, moves every war to its next step, or ends the event. |
| `@shutdown` | 10 | Starts the server shutdown countdown. |

### Reference

#### Class ids

| Id | Class | Id | Class | Id | Class |
|---|---|---|---|---|---|
| 0 | Human Fighter | 7 | Street Fighter | 14 | Shadow Knight |
| 1 | Human Mystic | 8 | Swordsman | 15 | Dende Priest |
| 2 | Human Engineer | 9 | Crane Hermit | 16 | Poko Priest |
| 3 | Namekian Warrior | 10 | Turtle Hermit | 17 | Ultimate Majin |
| 4 | Namekian Dragon Clan | 11 | Gun Mania | 18 | Grand Chef Majin |
| 5 | Mighty Majin | 12 | Mech Mania | 19 | Plasma Majin |
| 6 | Wonder Majin | 13 | Dark Warrior | 20 | Karma Majin |

`@startgm` and `@addmasteritem` take the master class id (7–20) that the character's base class can become.

#### Teleport places

| Id | Place | Id | Place |
|---|---|---|---|
| 0 | Yahoi | 10 | Mermaid |
| 1 | Yureka | 11 | Gannet |
| 2 | Dalpang | 12 | Emerald |
| 3 | Dragon | 13 | Tembarin |
| 4 | Baee | 14 | Cell |
| 5 | Ajirang | 15 | Buu |
| 6 | Karinga 1 | 16 | CC |
| 7 | Karinga 2 | 17 | Mushroom |
| 8 | Great Tree | 18 | Papaya |
| 9 | Karinga 3 | | |

## Acknowledgements

- **DBOG**, whose source code this project started from.
- **The [OpenDBO](https://github.com/OpenDBO) contributors**, who keep it going: the x64 port, the fixes, and the features ported from the retail clients.

If you use this work, credit the OpenDBO project.
