# Creates one CMake target per generated vcxproj description.
#
# MSVC semantics kept on purpose:
#  * include dirs and defines are PRIVATE (vcxproj settings never propagate);
#  * no PCH by default: MSVC /Yu requires every such file to contain the
#    #include of the PCH header (otherwise C1010), so a plain compile matches.
#    The PCH header directory is added to the include path because MSVC finds
#    the PCH by name while clang needs the real file.
#  * libraries are STATIC, servers are executables (link errors are expected in L1).

function(dbo_add_vcxproj_target t)
  set(_kind ${DBO_${t}_KIND})
  dbo_filter_linux_excludes(${t} _sources)

  if(_kind STREQUAL "INTERFACE")
    add_library(${t} INTERFACE)
    return()
  elseif(_kind STREQUAL "EXECUTABLE")
    if(NOT DBO_LINUX_BUILD_EXECUTABLES)
      add_library(${t} OBJECT ${_sources})
    else()
      add_executable(${t} ${_sources})
    endif()
  else()
    add_library(${t} STATIC ${_sources})
  endif()

  set_target_properties(${t} PROPERTIES
    CXX_STANDARD ${DBO_${t}_CXX_STANDARD}
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF)
  target_compile_definitions(${t} PRIVATE ${DBO_${t}_DEFINES})
  target_include_directories(${t} PRIVATE ${DBO_${t}_INCLUDE_DIRS})
  if(DBO_SHIM_DIRS)
    target_include_directories(${t} SYSTEM BEFORE PRIVATE ${DBO_SHIM_DIRS})
  endif()
  if(DBO_PLATFORM_TARGET)
    target_link_libraries(${t} PRIVATE ${DBO_PLATFORM_TARGET})
  endif()
  target_compile_options(${t} PRIVATE ${DBO_COMMON_FLAGS})
  if(DBO_LINUX_STUB_DIR)
    target_compile_options(${t} PRIVATE "SHELL:-idirafter ${DBO_LINUX_STUB_DIR}")
  endif()

  if(DBO_LINUX_FORCE_PCH_INCLUDE AND DBO_${t}_PCH_USE_SOURCES)
    set(_use ${DBO_${t}_PCH_USE_SOURCES})
    list(FILTER _use INCLUDE REGEX "\\.(cpp|cxx|cc)$")
    # Absolute path: other projects' include dirs also hold a stdafx.h.
    set(_pch "${DBO_${t}_PCH_HEADER_PATH}")
    if(NOT _pch)
      set(_pch "${DBO_${t}_PCH_HEADER}")
    endif()
    set_source_files_properties(${_use} TARGET_DIRECTORY ${t}
      PROPERTIES COMPILE_OPTIONS "-include;${_pch}")
  endif()

  foreach(_d IN LISTS DBO_${t}_DEPENDS)
    if(TARGET ${_d})
      target_link_libraries(${t} PRIVATE ${_d})
    endif()
  endforeach()
endfunction()
