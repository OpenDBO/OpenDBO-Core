//*****************************************************************************
// NtlPlatformLinuxCrt.h  (Linux only, included by NtlPlatformLinux.h)
//
// Second batch of the Win32 / MSVC CRT surface, from the L1 error measurement
// (docs/LINUX-SERVER.md): CRT functions, path helpers, file
// attribute data, version/memory/time-zone structs and small Win32 types.
// Networking (WSA*, IOCP, GUID, LPFN_*) lives in NtlPlatformLinuxNet.h.
//*****************************************************************************
#ifndef _NTL_PLATFORM_LINUX_CRT_H_
#define _NTL_PLATFORM_LINUX_CRT_H_

#include <stdio.h>
#include <stdarg.h>
#include <string.h>
#include <strings.h>

// ---- Base types ----
typedef unsigned long long	DWORDLONG;
typedef DWORDLONG*			PDWORDLONG;
typedef UINT_PTR			WPARAM;
typedef LONG_PTR			LPARAM;
typedef LONG_PTR			LRESULT;
typedef ULONG64*			PULONG64;

// Win64 pointer truncation helpers (basetsd.h)
inline unsigned long	PtrToUlong( const void* p )		{ return (unsigned long)(ULONG_PTR)p; }
inline unsigned int		PtrToUint( const void* p )		{ return (unsigned int)(UINT_PTR)p; }
inline long				PtrToLong( const void* p )		{ return (long)(LONG_PTR)p; }
inline int				PtrToInt( const void* p )		{ return (int)(LONG_PTR)p; }
inline void*			ULongToPtr( unsigned long v )	{ return (void*)(ULONG_PTR)v; }
inline void*			UIntToPtr( unsigned int v )		{ return (void*)(UINT_PTR)v; }

// Always "valid" on Linux: the Windows check is unreliable too and the code only uses it as a guard.
inline BOOL IsBadReadPtr( const void* p, UINT_PTR )		{ return p == NULL; }
inline BOOL IsBadWritePtr( void* p, UINT_PTR )			{ return p == NULL; }

// ---- CRT ----
inline int _memicmp( const void* a, const void* b, size_t n )
{
	const unsigned char* x = (const unsigned char*)a;
	const unsigned char* y = (const unsigned char*)b;
	for ( size_t i = 0; i < n; ++i )
	{
		int cx = ( x[i] >= 'A' && x[i] <= 'Z' ) ? x[i] + 32 : x[i];
		int cy = ( y[i] >= 'A' && y[i] <= 'Z' ) ? y[i] + 32 : y[i];
		if ( cx != cy ) return cx - cy;
	}
	return 0;
}

// The scanf family: on MSVC, %s/%c/%[ take an extra buffer-size argument. The
// implementation in NtlPlatformLinuxCrt.cpp rewrites the format and drops those
// sizes (writing at most size-1 chars), so callers keep the MSVC argument list.
int		sscanf_s( const char* src, const char* fmt, ... );
int		fscanf_s( FILE* f, const char* fmt, ... );
int		vsscanf_s( const char* src, const char* fmt, va_list args );

#define fprintf_s		fprintf
#define printf_s		printf
#define vfprintf_s		vfprintf
#define vprintf_s		vprintf
int		vsnprintf_s( char* dst, size_t size, size_t count, const char* fmt, va_list args );
#ifdef __cplusplus
template <size_t N> inline int vsnprintf_s( char (&dst)[N], size_t count, const char* fmt, va_list args ) { return vsnprintf_s( dst, N, count, fmt, args ); }
#endif

// Win32 string functions (ANSI)
#define lstrlen			lstrlenA
#define lstrcpy			lstrcpyA
#define lstrcat			lstrcatA
#define lstrcmp			lstrcmpA
#define lstrcmpi		lstrcmpiA
inline int		lstrlenA( LPCSTR s )					{ return s ? (int)strlen( s ) : 0; }
inline LPSTR	lstrcpyA( LPSTR d, LPCSTR s )			{ return strcpy( d, s ); }
inline LPSTR	lstrcatA( LPSTR d, LPCSTR s )			{ return strcat( d, s ); }
inline int		lstrcmpA( LPCSTR a, LPCSTR b )			{ return strcmp( a, b ); }
inline int		lstrcmpiA( LPCSTR a, LPCSTR b )			{ return strcasecmp( a, b ); }

// Paths: Windows drive/dir/name/ext split on '/' and '\\'. Drive is always empty on Linux.
void	_splitpath( const char* path, char* drive, char* dir, char* fname, char* ext );
errno_t	_splitpath_s( const char* path, char* drive, size_t driveSize, char* dir, size_t dirSize, char* fname, size_t fnameSize, char* ext, size_t extSize );
void	_makepath( char* path, const char* drive, const char* dir, const char* fname, const char* ext );
errno_t	_makepath_s( char* path, size_t size, const char* drive, const char* dir, const char* fname, const char* ext );

// ---- Files ----
#define FILE_ATTRIBUTE_DEVICE			0x00000040
#define FILE_ATTRIBUTE_TEMPORARY		0x00000100
#define FILE_ATTRIBUTE_REPARSE_POINT	0x00000400	// symbolic link
#define FILE_ATTRIBUTE_COMPRESSED		0x00000800
#define FILE_FLAG_OPEN_REPARSE_POINT	0x00200000
#define FILE_FLAG_BACKUP_SEMANTICS		0x02000000

typedef enum _GET_FILEEX_INFO_LEVELS { GetFileExInfoStandard, GetFileExMaxInfoLevel } GET_FILEEX_INFO_LEVELS;
typedef struct _WIN32_FILE_ATTRIBUTE_DATA
{
	DWORD		dwFileAttributes;
	FILETIME	ftCreationTime;
	FILETIME	ftLastAccessTime;
	FILETIME	ftLastWriteTime;
	DWORD		nFileSizeHigh;
	DWORD		nFileSizeLow;
} WIN32_FILE_ATTRIBUTE_DATA, *LPWIN32_FILE_ATTRIBUTE_DATA;
BOOL	GetFileAttributesExA( LPCSTR path, GET_FILEEX_INFO_LEVELS level, LPVOID info );
#define	GetFileAttributesEx		GetFileAttributesExA
HANDLE	CreateFileW( LPCWSTR name, DWORD access, DWORD share, LPSECURITY_ATTRIBUTES sa, DWORD disposition, DWORD flags, HANDLE hTemplate );

// ---- Text / code pages ----
#define WC_ERR_INVALID_CHARS		0x00000080
#define MAX_LEADBYTES				12
#define MAX_DEFAULTCHAR				2
typedef struct _cpinfo
{
	UINT	MaxCharSize;
	BYTE	DefaultChar[MAX_DEFAULTCHAR];
	BYTE	LeadByte[MAX_LEADBYTES];
} CPINFO, *LPCPINFO;
BOOL	GetCPInfo( UINT codePage, LPCPINFO info );
BOOL	IsDBCSLeadByteEx( UINT codePage, BYTE ch );

// ---- Message boxes (print to stderr, return the default button) ----
#ifndef MB_OK
#define MB_OK		0x00000000L
#endif
#define MB_OKCANCEL					0x00000001
#define MB_ABORTRETRYIGNORE			0x00000002
#define MB_YESNOCANCEL				0x00000003
#define MB_YESNO					0x00000004
#define MB_RETRYCANCEL				0x00000005
#ifndef MB_ICONERROR
#define MB_ICONERROR		0x00000010L
#endif
#define MB_ICONSTOP					MB_ICONERROR
#define MB_ICONQUESTION				0x00000020
#ifndef MB_ICONWARNING
#define MB_ICONWARNING		0x00000030L
#endif
#define MB_ICONEXCLAMATION			MB_ICONWARNING
#ifndef MB_ICONINFORMATION
#define MB_ICONINFORMATION		0x00000040L
#endif
#define MB_TOPMOST					0x00040000
#define IDOK						1
#define IDCANCEL					2
#define IDABORT						3
#define IDRETRY						4
#define IDIGNORE					5
#define IDYES						6
#define IDNO						7

// ---- Errors ----
#define FORMAT_MESSAGE_ALLOCATE_BUFFER	0x00000100
#define FORMAT_MESSAGE_IGNORE_INSERTS	0x00000200
#define FORMAT_MESSAGE_FROM_STRING		0x00000400
#define FORMAT_MESSAGE_FROM_HMODULE		0x00000800
#define FORMAT_MESSAGE_FROM_SYSTEM		0x00001000
#define FORMAT_MESSAGE_ARGUMENT_ARRAY	0x00002000
#define LANG_NEUTRAL					0x00
#define SUBLANG_DEFAULT					0x01
#define MAKELANGID( p, s )				( ( ( (WORD)(s) ) << 10 ) | (WORD)(p) )
// FROM_SYSTEM: strerror(code). ALLOCATE_BUFFER: *(char**)buffer gets malloc'd memory (free with LocalFree).
DWORD	FormatMessageA( DWORD flags, LPCVOID source, DWORD messageId, DWORD languageId, LPSTR buffer, DWORD size, va_list* args );
#define	FormatMessage		FormatMessageA
HLOCAL	LocalFree( HLOCAL mem );

// ---- System info ----
#define VER_PLATFORM_WIN32s				0
#define VER_PLATFORM_WIN32_WINDOWS		1
#define VER_PLATFORM_WIN32_NT			2
typedef struct _OSVERSIONINFOA
{
	DWORD	dwOSVersionInfoSize;
	DWORD	dwMajorVersion;
	DWORD	dwMinorVersion;
	DWORD	dwBuildNumber;
	DWORD	dwPlatformId;
	CHAR	szCSDVersion[128];
} OSVERSIONINFOA, OSVERSIONINFO, *LPOSVERSIONINFOA, *LPOSVERSIONINFO;
typedef OSVERSIONINFOA OSVERSIONINFOEXA;
typedef OSVERSIONINFOA OSVERSIONINFOEX;
BOOL	GetVersionExA( LPOSVERSIONINFOA info );	// fills uname() release numbers, platform = WIN32_NT
#define	GetVersionEx		GetVersionExA

typedef struct _PROCESS_MEMORY_COUNTERS
{
	DWORD	cb;
	DWORD	PageFaultCount;
	SIZE_T	PeakWorkingSetSize;
	SIZE_T	WorkingSetSize;
	SIZE_T	QuotaPeakPagedPoolUsage;
	SIZE_T	QuotaPagedPoolUsage;
	SIZE_T	QuotaPeakNonPagedPoolUsage;
	SIZE_T	QuotaNonPagedPoolUsage;
	SIZE_T	PagefileUsage;
	SIZE_T	PeakPagefileUsage;
} PROCESS_MEMORY_COUNTERS, *PPROCESS_MEMORY_COUNTERS;
typedef struct _PROCESS_MEMORY_COUNTERS_EX
{
	DWORD	cb;
	DWORD	PageFaultCount;
	SIZE_T	PeakWorkingSetSize;
	SIZE_T	WorkingSetSize;
	SIZE_T	QuotaPeakPagedPoolUsage;
	SIZE_T	QuotaPagedPoolUsage;
	SIZE_T	QuotaPeakNonPagedPoolUsage;
	SIZE_T	QuotaNonPagedPoolUsage;
	SIZE_T	PagefileUsage;
	SIZE_T	PeakPagefileUsage;
	SIZE_T	PrivateUsage;
} PROCESS_MEMORY_COUNTERS_EX;
// Reads /proc/self/status (VmRSS, VmHWM, VmSize, VmPeak) and /proc/self/stat (faults).
BOOL	GetProcessMemoryInfo( HANDLE process, PPROCESS_MEMORY_COUNTERS counters, DWORD cb );

typedef struct _IO_COUNTERS
{
	ULONGLONG	ReadOperationCount;
	ULONGLONG	WriteOperationCount;
	ULONGLONG	OtherOperationCount;
	ULONGLONG	ReadTransferCount;
	ULONGLONG	WriteTransferCount;
	ULONGLONG	OtherTransferCount;
} IO_COUNTERS, *PIO_COUNTERS;
BOOL	GetProcessIoCounters( HANDLE process, PIO_COUNTERS counters );	// /proc/self/io

// Thread CPU time in "cycles": nanoseconds of CLOCK_THREAD_CPUTIME_ID (only differences are used).
BOOL	QueryThreadCycleTime( HANDLE thread, PULONG64 cycles );

// ---- Time zone ----
#define TIME_ZONE_ID_UNKNOWN		0
#define TIME_ZONE_ID_STANDARD		1
#define TIME_ZONE_ID_DAYLIGHT		2
#define TIME_ZONE_ID_INVALID		((DWORD)0xFFFFFFFF)
typedef struct _TIME_ZONE_INFORMATION
{
	LONG		Bias;			// minutes, UTC = local + Bias
	WCHAR		StandardName[32];
	SYSTEMTIME	StandardDate;
	LONG		StandardBias;
	WCHAR		DaylightName[32];
	SYSTEMTIME	DaylightDate;
	LONG		DaylightBias;
} TIME_ZONE_INFORMATION, *PTIME_ZONE_INFORMATION, *LPTIME_ZONE_INFORMATION;
DWORD	GetTimeZoneInformation( LPTIME_ZONE_INFORMATION tz );	// from localtime_r / tm_gmtoff

// Process exit helpers (CharServer/QueryServer shutdown paths)
inline int _flushall( void ) { fflush( NULL ); return 0; }
BOOL	TerminateProcess( HANDLE hProcess, UINT uExitCode );	// current process only: _exit(code)
#ifndef ERROR_ENVVAR_NOT_FOUND
#define ERROR_ENVVAR_NOT_FOUND	203L
#endif
#ifndef E_INVALIDARG
#define E_INVALIDARG	((HRESULT)0x80070057)
#endif
// TCHAR printf (the servers build without UNICODE)
#ifndef _vsntprintf_s
#define _vsntprintf_s	_vsnprintf_s
#endif

// Language ids for FormatMessage (ignored on Linux: strerror text)
#ifndef LANG_NEUTRAL
#define LANG_NEUTRAL		0x00
#endif
#ifndef LANG_ENGLISH
#define LANG_ENGLISH		0x09
#endif
#ifndef SUBLANG_DEFAULT
#define SUBLANG_DEFAULT		0x01
#endif
#ifndef SUBLANG_ENGLISH_US
#define SUBLANG_ENGLISH_US		0x01
#endif

// psapi: the calling process as one module named after the executable
BOOL	EnumProcessModules( HANDLE hProcess, HMODULE* phModules, DWORD cb, LPDWORD pcbNeeded );
DWORD	GetModuleBaseNameA( HANDLE hProcess, HMODULE hModule, LPSTR buf, DWORD size );
#define	GetModuleBaseName	GetModuleBaseNameA

// Error codes and flags used by NtlLib/Shared
#ifndef ERROR_OUTOFMEMORY
#define ERROR_OUTOFMEMORY		14L
#endif
#ifndef ERROR_NOT_READY
#define ERROR_NOT_READY			21L
#endif
#ifndef ERROR_OLD_WIN_VERSION
#define ERROR_OLD_WIN_VERSION	1150L
#endif
#ifndef ERROR_EMPTY
#define ERROR_EMPTY				4306L
#endif
#ifndef WC_SEPCHARS
#define WC_SEPCHARS				0x00000020
#endif
#ifndef MB_SYSTEMMODAL
#define MB_SYSTEMMODAL			0x00001000L
#endif

// printf helpers
int		_vscprintf( const char* fmt, va_list args );			// length without the terminator
#define	wvsprintfA( buf, fmt, args )	vsprintf( buf, fmt, args )
#define	wvsprintf		wvsprintfA

// File times and attributes
BOOL	GetFileTime( HANDLE h, LPFILETIME pCreation, LPFILETIME pLastAccess, LPFILETIME pLastWrite );	// creation = change time
BOOL	SetFileTime( HANDLE h, const FILETIME* pCreation, const FILETIME* pLastAccess, const FILETIME* pLastWrite );	// creation ignored
BOOL	DosDateTimeToFileTime( WORD wFatDate, WORD wFatTime, LPFILETIME ft );
BOOL	SetFileAttributesA( LPCSTR name, DWORD attributes );	// READONLY toggles the write bits
#define	SetFileAttributes	SetFileAttributesA

// Environment
DWORD	GetEnvironmentVariableA( LPCSTR name, LPSTR buf, DWORD size );	// Win32 return convention over getenv
#define	GetEnvironmentVariable	GetEnvironmentVariableA

// Window messages (only the base value is used, as an id range)
#ifndef WM_USER
#define WM_USER		0x0400
#endif

// GUID / CoCreateGuid (random 128-bit ids; the servers only use them as random tokens)
#ifndef NTL_LINUX_GUID_DEFINED
#define NTL_LINUX_GUID_DEFINED
typedef struct _GUID
{
	DWORD	Data1;
	WORD	Data2;
	WORD	Data3;
	BYTE	Data4[8];
} GUID, UUID, *LPGUID;
#ifdef __cplusplus
typedef const GUID&	REFGUID;
#endif
#endif
HRESULT	CoCreateGuid( GUID* pGuid );		// version-4 GUID from getrandom()

// File mapping, mmap(MAP_SHARED) on the file (NtlPlatformLinux.cpp)
#define PAGE_READONLY			0x02
#define PAGE_READWRITE			0x04
#define PAGE_EXECUTE_READWRITE	0x40
#define FILE_MAP_COPY			0x0001
#define FILE_MAP_WRITE			0x0002
#define FILE_MAP_READ			0x0004
#define FILE_MAP_ALL_ACCESS		0xF001F
#ifndef ERROR_INVALID_ADDRESS
#define ERROR_INVALID_ADDRESS	487L
#endif
HANDLE	CreateFileMappingA( HANDLE hFile, LPSECURITY_ATTRIBUTES sa, DWORD flProtect, DWORD dwMaxSizeHigh, DWORD dwMaxSizeLow, LPCSTR name );
#define	CreateFileMapping		CreateFileMappingA
LPVOID	MapViewOfFile( HANDLE hMap, DWORD dwAccess, DWORD dwOffsetHigh, DWORD dwOffsetLow, SIZE_T dwBytes );
BOOL	UnmapViewOfFile( LPCVOID p );
BOOL	FlushViewOfFile( LPCVOID p, SIZE_T dwBytes );

#ifndef C_ASSERT
#define C_ASSERT( e ) static_assert( ( e ), #e )
#endif

#endif // _NTL_PLATFORM_LINUX_CRT_H_
