# Compiler setup for the Linux port. Use clang (gcc has no -mms-bitfields
# equivalent that matches MSVC for every case we checked).
# Per-target C++ standard comes from the vcxproj LanguageStandard
# (MSVC v142 "Default" = C++14, stdcpp17 = C++17).

set(CMAKE_CXX_EXTENSIONS OFF)          # -std=c++14, not gnu++14
set(CMAKE_C_STANDARD 11)
set(CMAKE_POSITION_INDEPENDENT_CODE OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

if(NOT WIN32 AND NOT CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  message(WARNING "DBO: the Linux build is meant for clang (packet layout flags are clang-checked).")
endif()

set(DBO_COMMON_FLAGS "")
if(CMAKE_SYSTEM_PROCESSOR MATCHES "x86_64|AMD64")
  list(APPEND DBO_COMMON_FLAGS -m64)
endif()

if(CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  # Report every error of every translation unit.
  list(APPEND DBO_COMMON_FLAGS -ferror-limit=0 -fno-color-diagnostics -fno-caret-diagnostics
       -fdiagnostics-show-option -ftemplate-backtrace-limit=2 -fmacro-backtrace-limit=2)
elseif(CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
  list(APPEND DBO_COMMON_FLAGS -fmax-errors=0 -fdiagnostics-color=never -fno-diagnostics-show-caret)
endif()

# REQUIRED on Linux (not a crutch): packet/table layout must be byte-identical to MSVC.
#  -fms-extensions : anonymous tagged structs inside unions (packet layouts use them)
#  -mms-bitfields  : MSVC bit-field layout
# Proven by scripts/linux/layout (packets, tables and structs identical MSVC vs clang).
option(DBO_LINUX_LAYOUT_FLAGS "Linux: -fms-extensions -mms-bitfields (required for MSVC-identical layout)" ON)
if(NOT WIN32 AND DBO_LINUX_LAYOUT_FLAGS)
  list(APPEND DBO_COMMON_FLAGS -fms-extensions -mms-bitfields)
endif()

# Measurement only: how much of what is left is MSVC's lazy template parsing.
if(DBO_LINUX_MS_COMPAT)
  if(CMAKE_CXX_COMPILER_ID MATCHES "Clang")
    list(APPEND DBO_COMMON_FLAGS -fdelayed-template-parsing)
  else()
    list(APPEND DBO_COMMON_FLAGS -fpermissive)
  endif()
endif()
