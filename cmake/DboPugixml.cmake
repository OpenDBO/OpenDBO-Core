# pugixml 1.16 (MIT): the Linux XML backend of NtlLib/Shared/NtlXMLLoader.
#
# Windows keeps MSXML/COM (NtlXMLDoc.cpp); on Linux CNtlXMLDoc and the small
# IXMLDOMNode/IXMLDOMNodeList subset the callers use are implemented on pugixml
# in NtlXMLDocLinux.cpp (listed in DBO_LINUX_EXTRA_NtlXMLLoader, cmake/DboLinuxExcludes.cmake).
#
# Sources come from scripts/deps/fetch-deps.py (GitHub release asset, SHA-256 in
# scripts/deps/deps.json) into ${DBO_THIRD_PARTY_ROOT}/pugixml-1.16.
# Included by CMakeLists.txt after every vcxproj target exists.
if(WIN32)
  return()
endif()

set(DBO_PUGIXML_ROOT "${DBO_THIRD_PARTY_ROOT}/pugixml-1.16" CACHE PATH "pugixml 1.16 source tree (contains src/pugixml.cpp)")

if(NOT EXISTS "${DBO_PUGIXML_ROOT}/src/pugixml.cpp" OR NOT EXISTS "${DBO_PUGIXML_ROOT}/src/pugixml.hpp")
  message(FATAL_ERROR
    "DBO: pugixml 1.16 not found in ${DBO_PUGIXML_ROOT} (needs src/pugixml.cpp and src/pugixml.hpp).\n"
    "It replaces MSXML on Linux (NtlXMLLoader). Get it with:\n"
    "    python scripts/deps/fetch-deps.py\n"
    "or point -DDBO_THIRD_PARTY_ROOT=<dir containing pugixml-1.16> / -DDBO_PUGIXML_ROOT=<pugixml-1.16> at a verified copy.")
endif()

if(NOT TARGET pugixml)
  add_library(pugixml STATIC "${DBO_PUGIXML_ROOT}/src/pugixml.cpp")
  set_target_properties(pugixml PROPERTIES
    CXX_STANDARD 11
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF
    POSITION_INDEPENDENT_CODE ON)
  # Consumers include <pugixml.hpp>; SYSTEM keeps its warnings out of our logs.
  target_include_directories(pugixml SYSTEM PUBLIC "${DBO_PUGIXML_ROOT}/src")
endif()

# NtlXMLLoader compiles against it; every target that links NtlXMLLoader gets it too
# (explicitly, so it also works when executables are OBJECT libraries).
set(_dbo_pugixml_users "")
if(TARGET NtlXMLLoader)
  target_link_libraries(NtlXMLLoader PRIVATE pugixml)
  list(APPEND _dbo_pugixml_users NtlXMLLoader)
endif()
foreach(_t IN LISTS DBO_ALL_TARGETS)
  if(TARGET ${_t} AND NOT _t STREQUAL "NtlXMLLoader")
    list(FIND DBO_${_t}_DEPENDS NtlXMLLoader _idx)
    get_target_property(_type ${_t} TYPE)
    if(NOT _idx EQUAL -1 AND NOT _type STREQUAL "INTERFACE_LIBRARY")
      target_link_libraries(${_t} PRIVATE pugixml)
      list(APPEND _dbo_pugixml_users ${_t})
    endif()
  endif()
endforeach()
message(STATUS "DBO: pugixml      = ${DBO_PUGIXML_ROOT} (linked to: ${_dbo_pugixml_users})")
