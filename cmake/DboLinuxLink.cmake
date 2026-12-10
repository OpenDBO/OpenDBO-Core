# Linux: system libraries the servers link (Windows links them through the .vcxproj files).
#
#  * MySQL C API  -> MariaDB Connector/C (libmariadb-dev). The code only uses the C functions
#                    (mysql_init/real_connect/query/...), my_bool and MYSQL_OPT_RECONNECT, which
#                    Connector/C keeps. Its headers go FIRST (-I, not -isystem) so that
#                    "mysql.h" never resolves to the MySQL 5.7 Windows headers in NtlLib/Server/mysql57.
#  * the project's own static libraries are linked as a rescanned group: the vcxproj
#    dependency lists have cycles that MSVC's linker resolves on its own.
if(WIN32)
  return()
endif()

find_program(DBO_MARIADB_CONFIG NAMES mariadb_config mysql_config)
if(DBO_MARIADB_CONFIG)
  execute_process(COMMAND ${DBO_MARIADB_CONFIG} --variable=pkgincludedir
                  OUTPUT_VARIABLE DBO_MARIADB_INCLUDE OUTPUT_STRIP_TRAILING_WHITESPACE ERROR_QUIET)
  if(NOT DBO_MARIADB_INCLUDE)
    set(DBO_MARIADB_INCLUDE "/usr/include/mariadb")
  endif()
  execute_process(COMMAND ${DBO_MARIADB_CONFIG} --libs
                  OUTPUT_VARIABLE DBO_MARIADB_LIBS OUTPUT_STRIP_TRAILING_WHITESPACE)
  separate_arguments(DBO_MARIADB_LIBS UNIX_COMMAND "${DBO_MARIADB_LIBS}")
else()
  message(WARNING "DBO: mariadb_config not found (apt install libmariadb-dev); servers will not link")
endif()

foreach(_t IN LISTS DBO_ALL_TARGETS)
  if(NOT TARGET ${_t})
    continue()
  endif()
  get_target_property(_type ${_t} TYPE)
  if(_type STREQUAL "INTERFACE_LIBRARY")
    continue()
  endif()
  # MariaDB headers before the repo's mysql57 headers
  if(DBO_MARIADB_INCLUDE AND "${DBO_${_t}_INCLUDE_DIRS}" MATCHES "mysql57")
    target_include_directories(${_t} BEFORE PRIVATE "${DBO_MARIADB_INCLUDE}")
  endif()
  if(_type STREQUAL "EXECUTABLE")
    set(_deps "")
    foreach(_d IN LISTS DBO_${_t}_DEPENDS)
      if(TARGET ${_d})
        get_target_property(_dt ${_d} TYPE)
        if(_dt STREQUAL "STATIC_LIBRARY")
          list(APPEND _deps ${_d})
        endif()
      endif()
    endforeach()
    if(_deps)
      target_link_libraries(${_t} PRIVATE "$<LINK_GROUP:RESCAN,${_deps}>")
    endif()
    target_link_libraries(${_t} PRIVATE ${DBO_MARIADB_LIBS} pthread dl rt)
    if(CMAKE_CXX_COMPILER_ID MATCHES "Clang")
      # -fms-extensions turns `#pragma comment(lib, "psapi.lib")` into ELF dependent-library
      # entries; the Windows import libs do not exist here, so lld must ignore them.
      target_link_options(${_t} PRIVATE -fuse-ld=lld -Wl,--no-dependent-libraries)
    endif()
  endif()
endforeach()

message(STATUS "DBO: mariadb      = ${DBO_MARIADB_INCLUDE} ${DBO_MARIADB_LIBS}")
