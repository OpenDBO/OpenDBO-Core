# Recast/Detour v1.6.0 (zlib): navigation backend of NtlNavi on Linux (and optional on Windows).
#
# NtlNavi's router ([Navigator] Backend=pathengine|detour|shadow) talks to
# Source/NtlNaviDetour.cpp, which reads baked tiles from <DetourDataPath>/<world>/
# (navi_detour.idx, <group>.dtground, <group>_<radiusCm>.dtnav). Only the Detour
# runtime is needed by the servers; Recast (the baker) is built only when the
# offline tools ask for it (DBO_DETOUR_BUILD_RECAST).
#
# Sources come from scripts/deps/fetch-deps.py (GitHub release asset, SHA-256 in
# scripts/deps/deps.json) into ${DBO_THIRD_PARTY_ROOT}/recastnavigation-1.6.0.
# Included by CMakeLists.txt after every vcxproj target exists.
if(WIN32)
  return()
endif()

set(DBO_DETOUR_ROOT "${DBO_THIRD_PARTY_ROOT}/recastnavigation-1.6.0" CACHE PATH
    "recastnavigation 1.6.0 source tree (contains Detour/ and Recast/)")
option(DBO_DETOUR_BUILD_RECAST "Also build the Recast library (offline bake tools only)" OFF)

set(_dbo_navi_dir "${DBO_SOURCE_ROOT}/NtlLib/Shared/NtlNavi")
set(_dbo_navi_detour_sources
  "${_dbo_navi_dir}/Source/NtlNaviDetour.cpp"
  "${_dbo_navi_dir}/Source/NtlNaviDetourCore.cpp")

if(NOT EXISTS "${DBO_DETOUR_ROOT}/Detour/Include/DetourNavMesh.h")
  # Same behaviour as the vcxproj without third_party: NtlNaviDetour.cpp compiles to a stub
  # (NaviGetDetourBackend() == NULL) and every world has no navigation on Linux.
  message(WARNING
    "DBO: Recast/Detour 1.6.0 not found in ${DBO_DETOUR_ROOT}. NtlNavi is built WITHOUT the Detour "
    "backend: on Linux no world will have navigation. Get it with\n"
    "    python scripts/deps/fetch-deps.py\n"
    "or point -DDBO_THIRD_PARTY_ROOT / -DDBO_DETOUR_ROOT at a verified copy.")
  if(TARGET NtlNavi)
    get_target_property(_src NtlNavi SOURCES)
    foreach(_f IN LISTS _dbo_navi_detour_sources)
      list(FIND _src "${_f}" _idx)
      if(_idx EQUAL -1)
        target_sources(NtlNavi PRIVATE "${_f}")
      endif()
    endforeach()
  endif()
  return()
endif()

file(GLOB _dbo_detour_sources "${DBO_DETOUR_ROOT}/Detour/Source/*.cpp")
if(NOT TARGET DboDetour)
  add_library(DboDetour STATIC ${_dbo_detour_sources})
  set_target_properties(DboDetour PROPERTIES
    CXX_STANDARD 14
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF
    POSITION_INDEPENDENT_CODE ON)
  # SYSTEM keeps third-party warnings out of our logs.
  target_include_directories(DboDetour SYSTEM PUBLIC "${DBO_DETOUR_ROOT}/Detour/Include")
endif()

if(DBO_DETOUR_BUILD_RECAST AND NOT TARGET DboRecast)
  file(GLOB _dbo_recast_sources "${DBO_DETOUR_ROOT}/Recast/Source/*.cpp")
  add_library(DboRecast STATIC ${_dbo_recast_sources})
  set_target_properties(DboRecast PROPERTIES
    CXX_STANDARD 14
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF
    POSITION_INDEPENDENT_CODE ON)
  target_include_directories(DboRecast SYSTEM PUBLIC "${DBO_DETOUR_ROOT}/Recast/Include")
endif()

set(_dbo_detour_users "")
if(TARGET NtlNavi)
  # The vcxproj compiles the Detour sources inside NtlNavi.lib; here they live in DboDetour.
  # Drop them from NtlNavi if a regenerated cmake/generated/NtlNavi.cmake lists them, and make
  # sure the backend itself is there even with an older generated list.
  get_target_property(_src NtlNavi SOURCES)
  set(_keep "")
  foreach(_f IN LISTS _src)
    if(NOT _f MATCHES "/recastnavigation-[^/]*/")
      list(APPEND _keep "${_f}")
    endif()
  endforeach()
  foreach(_f IN LISTS _dbo_navi_detour_sources)
    list(FIND _keep "${_f}" _idx)
    if(_idx EQUAL -1)
      list(APPEND _keep "${_f}")
    endif()
  endforeach()
  set_property(TARGET NtlNavi PROPERTY SOURCES ${_keep})
  target_link_libraries(NtlNavi PRIVATE DboDetour)
  list(APPEND _dbo_detour_users NtlNavi)
endif()

# Every target that links NtlNavi gets Detour too (explicitly, so it also works when
# executables are OBJECT libraries).
foreach(_t IN LISTS DBO_ALL_TARGETS)
  if(TARGET ${_t} AND NOT _t STREQUAL "NtlNavi")
    list(FIND DBO_${_t}_DEPENDS NtlNavi _idx)
    get_target_property(_type ${_t} TYPE)
    if(NOT _idx EQUAL -1 AND NOT _type STREQUAL "INTERFACE_LIBRARY")
      target_link_libraries(${_t} PRIVATE DboDetour)
      list(APPEND _dbo_detour_users ${_t})
    endif()
  endif()
endforeach()
message(STATUS "DBO: detour       = ${DBO_DETOUR_ROOT} (linked to: ${_dbo_detour_users}; recast=${DBO_DETOUR_BUILD_RECAST})")
