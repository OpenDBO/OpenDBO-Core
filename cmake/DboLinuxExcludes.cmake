# Sources that are Windows-only by design and are dropped from the Linux build.
# Keys are target names, values are regexes matched against the source path.
#
# NtlNavi: PathEngine is a closed Windows-only DLL. Everything that uses the
# PathEngine SDK types (iMesh, iShape, cPosition, ...) is excluded; the Detour
# backend will replace it (see docs/LINUX-SERVER.md, L5).
# Kept: router, loading queue/threads, log, resource manager, utility, WE world.
# NOTE: precomp_navi.h still includes PathEngine/i_pathengine.h (headers only,
# no DLL needed to compile). Removing that include is a source edit for later.
set(DBO_LINUX_EXCLUDE_NtlNavi
  "/Source/NtlNaviImp\\.cpp$"
  "/Source/NtlNaviPathEngine\\.cpp$"
  "/Source/NtlNaviPE[^/]*\\.cpp$"
  "/Source/[^/]*_PE\\.cpp$"
  "/Source/NtlNaviIDGroupExporter\\.cpp$"
  "/Source/NtlNaviODGroupExporter\\.cpp$"
)

# Util: CryptRSA wraps CryptoAPI key blobs and no server uses it. Cipher.cpp stays
# (CCipher base for Blowfish/DES; NCGenRandomKey reads /dev/urandom on Linux).
set(DBO_LINUX_EXCLUDE_Util
  "/Util/CryptRSA\\.cpp$"
  # CFixedString*/CLogMessageManager*: not referenced outside themselves; CFixedStringA.cpp is UTF-16
  "/Util/CFixedString[^/]*\\.cpp$"
  "/Util/CLogMessageManager[^/]*\\.cpp$"
)

# Lua: lua.c and luac.c are the standalone interpreter/compiler (each has main()).
set(DBO_LINUX_EXCLUDE_Lua
  "/src/lua\\.c$"
  "/src/luac\\.c$"
)

# Linux-only sources (new files that exist only for the Linux build; the .vcxproj
# files stay untouched). Paths are relative to the repository root.
set(DBO_LINUX_EXTRA_NtlSystem
  "NtlLib/Server/NtlSystem/NtlPdhLinux.cpp"
)
# NtlXMLLoader: CNtlXMLDoc on pugixml (NtlXMLDoc.cpp is MSXML/COM and compiles to nothing on Linux).
# pugixml itself is added and linked by cmake/DboPugixml.cmake.
set(DBO_LINUX_EXTRA_NtlXMLLoader
  "NtlLib/Shared/NtlXMLLoader/NtlXMLDocLinux.cpp"
)

function(dbo_filter_linux_excludes target out_var)
  set(_src ${DBO_${target}_SOURCES})
  if(NOT WIN32)
    foreach(_extra IN LISTS DBO_LINUX_EXTRA_${target})
      list(APPEND _src "${DBO_SOURCE_ROOT}/${_extra}")
    endforeach()
  endif()
  set(_dropped "")
  if(NOT WIN32 AND (NOT target STREQUAL "NtlNavi" OR DBO_LINUX_EXCLUDE_PATHENGINE))
    foreach(_re IN LISTS DBO_LINUX_EXCLUDE_${target})
      foreach(_s IN LISTS _src)
        if(_s MATCHES "${_re}")
          list(APPEND _dropped "${_s}")
        endif()
      endforeach()
    endforeach()
  endif()
  if(_dropped)
    list(REMOVE_ITEM _src ${_dropped})
    list(LENGTH _dropped _n)
    message(STATUS "DBO: ${target}: ${_n} Windows-only sources excluded on Linux")
    foreach(_s IN LISTS _dropped)
      message(STATUS "DBO:   excluded ${_s}")
    endforeach()
  endif()
  set(${out_var} ${_src} PARENT_SCOPE)
endfunction()
