# DBO server - CMake build for Linux (clang).
#
# This build sits NEXT TO DboServer/DboServer.sln and the .vcxproj files,
# which stay the source of truth for Windows. Source lists, include dirs,
# defines and PCH settings are generated from the .vcxproj files by
#   python3 scripts/linux/gen-cmake-sources.py
# into cmake/generated/ (not committed). scripts/linux/build-linux.sh and the
# Dockerfile run it for you; run it by hand before calling cmake directly.
#
# Quick start (Ubuntu 24.04 / WSL):  scripts/linux/build-linux.sh
# See docs/LINUX-SERVER.md.
cmake_minimum_required(VERSION 3.20)
project(DboServerLinux LANGUAGES C CXX)

if(WIN32)
  message(WARNING "This CMake build targets the Linux port. On Windows use DboServer/DboServer.sln.")
endif()

set(DBO_SOURCE_ROOT "${CMAKE_CURRENT_SOURCE_DIR}")

option(DBO_LINUX_SHIM "Linux: add NtlLib/Shared/NtlPlatform(/linux_shim) as SYSTEM include dirs" ON)
option(DBO_LINUX_MS_COMPAT "Measurement only: add -fdelayed-template-parsing (MSVC lazy templates)" OFF)
option(DBO_LINUX_FORCE_PCH_INCLUDE
       "Force-include the PCH header (-include stdafx.h) in files that MSVC compiles with /Yu" OFF)
option(DBO_LINUX_EXCLUDE_PATHENGINE "Linux: drop NtlNavi sources that need the PathEngine SDK" ON)
set(DBO_LINUX_STUB_DIR "" CACHE PATH
    "Measurement only: folder with empty stand-ins for missing Windows headers (added with -idirafter)")
option(DBO_LINUX_BUILD_EXECUTABLES "Create the 6 server executables" ON)

include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboCompilerSetup.cmake")
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboPlatform.cmake")
if(NOT EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/cmake/generated/targets.cmake")
  message(FATAL_ERROR "cmake/generated is missing. Run: python3 scripts/linux/gen-cmake-sources.py")
endif()
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/generated/targets.cmake")
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboLinuxExcludes.cmake")
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboTargets.cmake")

foreach(_t IN LISTS DBO_ALL_TARGETS)
  dbo_add_vcxproj_target(${_t})
endforeach()

# Third-party libraries from scripts/deps/fetch-deps.py (third_party/). Each file adds its
# library target and links it to the targets that need it; missing files are skipped.
set(DBO_THIRD_PARTY_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/third_party" CACHE PATH "fetch-deps.py output")
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboPugixml.cmake" OPTIONAL)
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboDetour.cmake" OPTIONAL)
include("${CMAKE_CURRENT_SOURCE_DIR}/cmake/DboLinuxLink.cmake")

add_custom_target(dbo_all_servers)
foreach(_t IN LISTS DBO_SERVER_TARGETS)
  if(TARGET ${_t})
    add_dependencies(dbo_all_servers ${_t})
  endif()
endforeach()

message(STATUS "DBO: targets      = ${DBO_ALL_TARGETS}")
message(STATUS "DBO: shim         = ${DBO_LINUX_SHIM} (${DBO_SHIM_STATUS})")
message(STATUS "DBO: ms compat    = ${DBO_LINUX_MS_COMPAT}")
message(STATUS "DBO: stub dir     = ${DBO_LINUX_STUB_DIR}")
