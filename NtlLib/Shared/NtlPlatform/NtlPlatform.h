//*****************************************************************************
// NtlPlatform.h
//
// Single entry point for platform-specific code of the server and its libraries.
//
// Windows: includes the same system headers the code always used. Nothing else
//          changes on Windows (the Windows build must stay byte-for-byte the same).
// Linux:   provides the subset of the Win32 / MSVC CRT surface the server uses,
//          implemented on POSIX (NtlPlatformLinux.h / .cpp). The headers in
//          linux_shim/ (windows.h, winsock2.h, tchar.h, ...) forward here, so the
//          existing #include <windows.h> lines keep working without edits.
//
// See docs/LINUX-SERVER.md (phase L0).
//*****************************************************************************
#ifndef _NTL_PLATFORM_H_
#define _NTL_PLATFORM_H_

#if defined(_WIN32)

#	include <winsock2.h>
#	include <windows.h>
#	include <tchar.h>
#	ifdef __cplusplus
#		include "NtlWide.h"
#	endif

#	define NTL_PLATFORM_WINDOWS	1

#else

#	define NTL_PLATFORM_LINUX	1
#	include "NtlPlatformLinux.h"

#endif

#endif // _NTL_PLATFORM_H_
