@echo off
rem Builds NaviBake.exe (PathEngine -> Recast/Detour bake + compare + index, bake-mesh for new maps) and NaviDtCheck.exe (Detour-only harness).
rem Usage: build.cmd [output dir]   (default %TEMP%\dbo-navibake; nothing is written into the source tree)
rem Needs Visual Studio 2019/2022 x64 tools (vcvars64.bat) and third_party\recastnavigation-1.6.0
rem (python scripts\deps\fetch-deps.py). Not part of DboServer.sln: it is an offline tool.
setlocal
set "HERE=%~dp0"
set "ROOT=%HERE%..\..\..\..\.."
set "RC=%ROOT%\third_party\recastnavigation-1.6.0"
set "OUT=%~1"
if "%OUT%"=="" set "OUT=%TEMP%\dbo-navibake"
if not exist "%RC%\Detour\Include\DetourNavMesh.h" (
  echo Recast/Detour 1.6.0 not found in %RC% - run python scripts\deps\fetch-deps.py
  exit /b 2
)
rem NDEBUG: Recast 1.6.0 asserts when taking the address of element 0 of an empty vector (harmless reads, e.g. a polygon whose detail walk fails); release semantics like the upstream builds.
rem A developer prompt for x64 already has everything; else load vcvars64 (VCVARS overrides the path).
if /i not "%VSCMD_ARG_TGT_ARCH%"=="x64" (
  if not defined VCVARS for /f "usebackq delims=" %%i in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -property installationPath`) do set "VCVARS=%%i\VC\Auxiliary\Build\vcvars64.bat"
  call "%%VCVARS%%" >nul || exit /b 2
)
if not exist "%OUT%\obj" mkdir "%OUT%\obj"
set "NAVI=%HERE%..\.."
set CFLAGS=/nologo /O2 /EHsc /MT /std:c++14 /W3 /D_CRT_SECURE_NO_WARNINGS /DNDEBUG /I"%NAVI%\Source" /I"%NAVI%\PathEngine" /I"%RC%\Detour\Include" /I"%RC%\Recast\Include"
cl %CFLAGS% /Fo"%OUT%\obj\\" /Fe"%OUT%\NaviBake.exe" "%HERE%NaviBake.cpp" "%HERE%NaviBakeMesh.cpp" "%NAVI%\Source\NtlNaviDetourCore.cpp" "%RC%\Detour\Source\*.cpp" "%RC%\Recast\Source\*.cpp" psapi.lib || exit /b 1
cl %CFLAGS% /Fo"%OUT%\obj\\" /Fe"%OUT%\NaviDtCheck.exe" "%HERE%NaviDtCheck.cpp" "%NAVI%\Source\NtlNaviDetourCore.cpp" "%RC%\Detour\Source\*.cpp" || exit /b 1
echo built %OUT%\NaviBake.exe and %OUT%\NaviDtCheck.exe
