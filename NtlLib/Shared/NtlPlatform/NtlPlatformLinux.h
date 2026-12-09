//*****************************************************************************
// NtlPlatformLinux.h
//
// Linux implementation of the Win32 / MSVC surface used by the server.
// Include NtlPlatform.h (or any linux_shim header), not this file.
//
// Rules:
//  - Every type keeps the Windows size: DWORD and LONG are 32-bit here even
//    though `long` is 64-bit on Linux. Packets and tables depend on it.
//  - WCHAR is char16_t (2 bytes, UTF-16, same layout as Windows). Wide string
//    helpers live in NtlWide.h.
//  - Only what the server uses is implemented. Add more when the Linux build
//    asks for it (scripts/linux/classify-errors.py lists what is missing).
//*****************************************************************************
#ifndef _NTL_PLATFORM_LINUX_H_
#define _NTL_PLATFORM_LINUX_H_

#if defined(_WIN32)
#	error "NtlPlatformLinux.h is for non-Windows builds only"
#endif

#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <stdarg.h>
#include <errno.h>
#include <time.h>
#include <ctype.h>
#include <math.h>
#include <limits.h>
#include <float.h>
#include <assert.h>
#include <unistd.h>
#include <fcntl.h>
#include <pthread.h>
#include <sched.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <sys/socket.h>
#include <sys/ioctl.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <arpa/inet.h>
#include <netdb.h>

#ifdef __cplusplus
#	include <type_traits>
#	include <algorithm>
#endif

//-----------------------------------------------------------------------------
// Calling conventions, MSVC keywords and attributes
//-----------------------------------------------------------------------------
#define WINAPI
#define APIENTRY
#define CALLBACK
#define __stdcall
#define __cdecl
#define __fastcall
#define __thiscall
#define __clrcall
#define IN
#define OUT
#define OPTIONAL
#define CONST const
#define FAR
#define NEAR

#define __forceinline	inline __attribute__((always_inline))
#define __int64			long long
#define __int32			int
#define __int16			short
#define __int8			char
#define __noop			((void)0)
#define __assume(x)		((void)0)
#define __debugbreak()	__builtin_trap()

// __declspec(x) -> NTL_DECLSPEC_x, so each attribute maps to its GCC/Clang form.
#define __declspec(x)				NTL_DECLSPEC_##x
#define NTL_DECLSPEC_dllexport		__attribute__((visibility("default")))
#define NTL_DECLSPEC_dllimport
#define NTL_DECLSPEC_novtable
#define NTL_DECLSPEC_noinline		__attribute__((noinline))
#define NTL_DECLSPEC_noreturn		__attribute__((noreturn))
#define NTL_DECLSPEC_nothrow		__attribute__((nothrow))
#define NTL_DECLSPEC_thread			thread_local
#define NTL_DECLSPEC_selectany		__attribute__((weak))
#define NTL_DECLSPEC_naked			__attribute__((naked))
#define NTL_DECLSPEC_deprecated		__attribute__((deprecated))
#define NTL_DECLSPEC_align(n)		__attribute__((aligned(n)))
#define NTL_DECLSPEC_property(...)
#define NTL_DECLSPEC_uuid(...)

#define UNREFERENCED_PARAMETER(P)	((void)(P))
#define DBG_UNREFERENCED_PARAMETER(P)	((void)(P))
#define DBG_UNREFERENCED_LOCAL_VARIABLE(V)	((void)(V))

//-----------------------------------------------------------------------------
// Base types (Windows LLP64 sizes; 64-bit types are long long like unsigned __int64)
//-----------------------------------------------------------------------------
typedef int					BOOL;
typedef uint8_t				BOOLEAN;
typedef uint8_t				BYTE;
typedef uint16_t			WORD;
typedef uint32_t			DWORD;
typedef int32_t				LONG;
typedef uint32_t			ULONG;
typedef int16_t				SHORT;
typedef uint16_t			USHORT;
typedef char				CHAR;
typedef unsigned char		UCHAR;
typedef int					INT;
typedef unsigned int		UINT;
typedef float				FLOAT;
typedef double				DOUBLE;
typedef int8_t				INT8;
typedef uint8_t				UINT8;
typedef int16_t				INT16;
typedef uint16_t			UINT16;
typedef int32_t				INT32;
typedef uint32_t			UINT32;
typedef long long			INT64;
typedef unsigned long long	UINT64;
typedef int32_t				LONG32;
typedef uint32_t			ULONG32;
typedef uint32_t			DWORD32;
typedef long long			LONG64;
typedef unsigned long long	ULONG64;
typedef unsigned long long	DWORD64;
typedef long long			LONGLONG;
typedef unsigned long long	ULONGLONG;
typedef intptr_t			INT_PTR;
typedef uintptr_t			UINT_PTR;
typedef intptr_t			LONG_PTR;
typedef uintptr_t			ULONG_PTR;
typedef uintptr_t			DWORD_PTR;
typedef size_t				SIZE_T;
typedef intptr_t			SSIZE_T;
typedef LONG				HRESULT;
typedef WORD				ATOM;
typedef DWORD				COLORREF;
typedef DWORD				LCID;
typedef DWORD				ACCESS_MASK;

#ifdef __cplusplus
typedef char16_t			WCHAR;		// UTF-16, 2 bytes like Windows (see NtlWide.h)
#else
typedef uint16_t			WCHAR;
#endif
typedef char				TCHAR;		// projects are built with CharacterSet=MultiByte
typedef char				_TCHAR;
typedef unsigned char		_TUCHAR;

typedef void				VOID;
typedef void*				PVOID;
typedef void*				LPVOID;
typedef const void*			LPCVOID;
typedef CHAR*				PCHAR;
typedef CHAR*				LPSTR;
typedef CHAR*				PSTR;
typedef const CHAR*			LPCSTR;
typedef const CHAR*			PCSTR;
typedef WCHAR*				LPWSTR;
typedef WCHAR*				PWSTR;
typedef const WCHAR*		LPCWSTR;
typedef const WCHAR*		PCWSTR;
typedef WCHAR*				PWCHAR;
typedef TCHAR*				LPTSTR;
typedef const TCHAR*		LPCTSTR;
typedef BYTE*				PBYTE;
typedef BYTE*				LPBYTE;
typedef WORD*				PWORD;
typedef WORD*				LPWORD;
typedef DWORD*				PDWORD;
typedef DWORD*				LPDWORD;
typedef LONG*				PLONG;
typedef LONG*				LPLONG;
typedef ULONG*				PULONG;
typedef INT*				PINT;
typedef INT*				LPINT;
typedef UINT*				PUINT;
typedef BOOL*				PBOOL;
typedef BOOL*				LPBOOL;
typedef FLOAT*				PFLOAT;
typedef SIZE_T*				PSIZE_T;
typedef ULONG_PTR*			PULONG_PTR;
typedef LONGLONG*			PLONGLONG;
typedef ULONGLONG*			PULONGLONG;

typedef void*				HANDLE;
typedef HANDLE*				PHANDLE;
typedef HANDLE*				LPHANDLE;
typedef void*				HMODULE;
typedef void*				HINSTANCE;
typedef void*				HWND;
typedef void*				HKEY;
typedef void*				HGLOBAL;
typedef void*				HLOCAL;
typedef void*				FARPROC;

#ifndef TRUE
#	define TRUE		1
#endif
#ifndef FALSE
#	define FALSE	0
#endif
#ifndef NULL
#	define NULL		0
#endif

#define MAX_PATH					260
#define _MAX_PATH					260
#define _MAX_DRIVE					3
#define _MAX_DIR					256
#define _MAX_FNAME					256
#define _MAX_EXT					256
#define INFINITE					0xFFFFFFFF
#define INVALID_HANDLE_VALUE		((HANDLE)(intptr_t)-1)
#define INVALID_FILE_SIZE			((DWORD)0xFFFFFFFF)
#define INVALID_FILE_ATTRIBUTES		((DWORD)-1)
#define INVALID_SET_FILE_POINTER	((DWORD)-1)

#define MAXBYTE		0xff
#define MAXWORD		0xffff
#define MAXDWORD	0xffffffff
#define MAXCHAR		0x7f
#define MAXSHORT	0x7fff
#define MAXLONG		0x7fffffff
#define MINCHAR		0x80
#define MINSHORT	0x8000
#define MINLONG		0x80000000
#define MAXLONGLONG	(0x7fffffffffffffffLL)
#define MAXINT_PTR	INTPTR_MAX
#define MAXUINT_PTR	UINTPTR_MAX
#define MAXUINT8	((UINT8)~((UINT8)0))
#define MAXUINT16	((UINT16)~((UINT16)0))
#define MAXUINT32	((UINT32)~((UINT32)0))
#define MAXUINT64	((UINT64)~((UINT64)0))
#define MAXINT32	((INT32)(MAXUINT32 >> 1))
#define MAXINT64	((INT64)(MAXUINT64 >> 1))
#define _I64_MAX	INT64_MAX
#define _I64_MIN	INT64_MIN
#define _UI64_MAX	UINT64_MAX
#define _I32_MAX	INT32_MAX
#define _UI32_MAX	UINT32_MAX

#define S_OK		((HRESULT)0)
#define S_FALSE		((HRESULT)1)
#define E_FAIL		((HRESULT)0x80004005)
#define SUCCEEDED(hr)	(((HRESULT)(hr)) >= 0)
#define FAILED(hr)		(((HRESULT)(hr)) < 0)

#define LOBYTE(w)			((BYTE)(((DWORD_PTR)(w)) & 0xff))
#define HIBYTE(w)			((BYTE)((((DWORD_PTR)(w)) >> 8) & 0xff))
#define LOWORD(l)			((WORD)(((DWORD_PTR)(l)) & 0xffff))
#define HIWORD(l)			((WORD)((((DWORD_PTR)(l)) >> 16) & 0xffff))
#define MAKEWORD(a, b)		((WORD)(((BYTE)(((DWORD_PTR)(a)) & 0xff)) | ((WORD)((BYTE)(((DWORD_PTR)(b)) & 0xff))) << 8))
#define MAKELONG(a, b)		((LONG)(((WORD)(((DWORD_PTR)(a)) & 0xffff)) | ((DWORD)((WORD)(((DWORD_PTR)(b)) & 0xffff))) << 16))
#define MAKELPARAM(l, h)	((LONG_PTR)(DWORD)MAKELONG(l, h))

#define ZeroMemory(d, n)		memset((d), 0, (n))
#define SecureZeroMemory(d, n)	memset((d), 0, (n))
#define FillMemory(d, n, f)		memset((d), (f), (n))
#define CopyMemory(d, s, n)		memcpy((d), (s), (n))
#define MoveMemory(d, s, n)		memmove((d), (s), (n))
#define RtlZeroMemory			ZeroMemory
#define RtlCopyMemory			CopyMemory

#ifdef __cplusplus
template <typename T, size_t N> char (&NtlCountOfHelper(T (&)[N]))[N];
#	define _countof(a)		(sizeof(NtlCountOfHelper(a)))
#	define ARRAYSIZE(a)		_countof(a)
#else
#	define _countof(a)		(sizeof(a) / sizeof((a)[0]))
#endif

typedef union _LARGE_INTEGER
{
	struct { DWORD LowPart; LONG HighPart; };
	struct { DWORD LowPart; LONG HighPart; } u;
	LONGLONG QuadPart;
} LARGE_INTEGER, *PLARGE_INTEGER;

typedef union _ULARGE_INTEGER
{
	struct { DWORD LowPart; DWORD HighPart; };
	struct { DWORD LowPart; DWORD HighPart; } u;
	ULONGLONG QuadPart;
} ULARGE_INTEGER, *PULARGE_INTEGER;

typedef struct _FILETIME
{
	DWORD dwLowDateTime;
	DWORD dwHighDateTime;
} FILETIME, *PFILETIME, *LPFILETIME;

typedef struct _SYSTEMTIME
{
	WORD wYear;
	WORD wMonth;
	WORD wDayOfWeek;
	WORD wDay;
	WORD wHour;
	WORD wMinute;
	WORD wSecond;
	WORD wMilliseconds;
} SYSTEMTIME, *PSYSTEMTIME, *LPSYSTEMTIME;

typedef struct _SYSTEM_INFO
{
	WORD wProcessorArchitecture;
	WORD wReserved;
	DWORD dwPageSize;
	LPVOID lpMinimumApplicationAddress;
	LPVOID lpMaximumApplicationAddress;
	DWORD_PTR dwActiveProcessorMask;
	DWORD dwNumberOfProcessors;
	DWORD dwProcessorType;
	DWORD dwAllocationGranularity;
	WORD wProcessorLevel;
	WORD wProcessorRevision;
} SYSTEM_INFO, *LPSYSTEM_INFO;

typedef struct _MEMORYSTATUSEX
{
	DWORD dwLength;
	DWORD dwMemoryLoad;
	ULONGLONG ullTotalPhys;
	ULONGLONG ullAvailPhys;
	ULONGLONG ullTotalPageFile;
	ULONGLONG ullAvailPageFile;
	ULONGLONG ullTotalVirtual;
	ULONGLONG ullAvailVirtual;
	ULONGLONG ullAvailExtendedVirtual;
} MEMORYSTATUSEX, *LPMEMORYSTATUSEX;

typedef struct _SECURITY_ATTRIBUTES
{
	DWORD nLength;
	LPVOID lpSecurityDescriptor;
	BOOL bInheritHandle;
} SECURITY_ATTRIBUTES, *PSECURITY_ATTRIBUTES, *LPSECURITY_ATTRIBUTES;

typedef struct _OVERLAPPED
{
	ULONG_PTR Internal;
	ULONG_PTR InternalHigh;
	union { struct { DWORD Offset; DWORD OffsetHigh; }; PVOID Pointer; };
	HANDLE hEvent;
} OVERLAPPED, *LPOVERLAPPED;

#ifdef __cplusplus
extern "C++" {
//-----------------------------------------------------------------------------
// min / max: windows.h macros accept mixed argument types. These templates do
// the same without being macros (macros would break the C++ standard library).
// For equal types std::min/std::max stay the better match.
//-----------------------------------------------------------------------------
template <typename A, typename B>
inline typename std::common_type<A, B>::type min(A a, B b)
{
	typedef typename std::common_type<A, B>::type T;
	return ((T)b < (T)a) ? (T)b : (T)a;
}
template <typename A, typename B>
inline typename std::common_type<A, B>::type max(A a, B b)
{
	typedef typename std::common_type<A, B>::type T;
	return ((T)a < (T)b) ? (T)b : (T)a;
}
}
#endif

//-----------------------------------------------------------------------------
// Errors
//-----------------------------------------------------------------------------
#define ERROR_SUCCESS				0L
#define NO_ERROR					0L
#define ERROR_FILE_NOT_FOUND		2L
#define ERROR_PATH_NOT_FOUND		3L
#define ERROR_ACCESS_DENIED			5L
#define ERROR_INVALID_HANDLE		6L
#define ERROR_NOT_ENOUGH_MEMORY		8L
#define ERROR_NO_MORE_FILES			18L
#define ERROR_HANDLE_EOF			38L
#define ERROR_FILE_EXISTS			80L
#define ERROR_INVALID_PARAMETER		87L
#define ERROR_INSUFFICIENT_BUFFER	122L
#define ERROR_ALREADY_EXISTS		183L
#define ERROR_IO_PENDING			997L
#define WAIT_OBJECT_0				0x00000000L
#define WAIT_ABANDONED				0x00000080L
#define WAIT_TIMEOUT				0x00000102L
#define ERROR_TIMEOUT				1460L
#define WAIT_FAILED					((DWORD)0xFFFFFFFF)
#define STILL_ACTIVE				259

DWORD	GetLastError( void );
void	SetLastError( DWORD dwErrCode );

//-----------------------------------------------------------------------------
// MSVC CRT: narrow strings
//-----------------------------------------------------------------------------
#define _TRUNCATE				((size_t)-1)
#define STRUNCATE				80
typedef int						errno_t;

#define _stricmp				strcasecmp
#define _strnicmp				strncasecmp
#define stricmp					strcasecmp
#define strnicmp				strncasecmp
#define _strcmpi				strcasecmp
#define strcmpi					strcasecmp
#define _strdup					strdup
#define _snprintf				snprintf
#define _vsnprintf				vsnprintf
#define _atoi64(s)				((long long)strtoll((s), NULL, 10))
#define _strtoi64				strtoll
#define _strtoui64				strtoull
#define _fileno					fileno
#define _unlink					unlink
#define _access					access
#define _getcwd					getcwd
#define _chdir					chdir
#define _rmdir					rmdir
#define _getpid					getpid
#define _isnan					isnan
#define _finite					isfinite
#define _hypot					hypot
#define _alloca					alloca
#define _strlwr					NtlStrLwr
#define _strupr					NtlStrUpr
#define strlwr					NtlStrLwr
#define strupr					NtlStrUpr
#define strtok_s				strtok_r
#define _mkdir(p)				mkdir((p), 0755)

char*	NtlStrLwr( char* s );
char*	NtlStrUpr( char* s );
inline errno_t _strlwr_s( char* s, size_t ) { NtlStrLwr( s ); return 0; }
inline errno_t _strupr_s( char* s, size_t ) { NtlStrUpr( s ); return 0; }
char*	_itoa( int value, char* buf, int radix );
char*	_ltoa( long value, char* buf, int radix );
char*	_ultoa( unsigned long value, char* buf, int radix );
char*	_i64toa( long long value, char* buf, int radix );
char*	_ui64toa( unsigned long long value, char* buf, int radix );
errno_t	_itoa_s( int value, char* buf, size_t size, int radix );
errno_t	_i64toa_s( long long value, char* buf, size_t size, int radix );
errno_t	_ui64toa_s( unsigned long long value, char* buf, size_t size, int radix );

errno_t	strcpy_s( char* dst, size_t size, const char* src );
errno_t	strncpy_s( char* dst, size_t size, const char* src, size_t count );
errno_t	strcat_s( char* dst, size_t size, const char* src );
errno_t	strncat_s( char* dst, size_t size, const char* src, size_t count );
int		sprintf_s( char* dst, size_t size, const char* fmt, ... ) __attribute__((format(printf, 3, 4)));
int		vsprintf_s( char* dst, size_t size, const char* fmt, va_list args );
int		_snprintf_s( char* dst, size_t size, size_t count, const char* fmt, ... ) __attribute__((format(printf, 4, 5)));
int		_vsnprintf_s( char* dst, size_t size, size_t count, const char* fmt, va_list args );
errno_t	fopen_s( FILE** ppFile, const char* name, const char* mode );
errno_t	localtime_s( struct tm* out, const time_t* t );		// MSVC argument order
errno_t	gmtime_s( struct tm* out, const time_t* t );
errno_t	memcpy_s( void* dst, size_t dstSize, const void* src, size_t count );
errno_t	memmove_s( void* dst, size_t dstSize, const void* src, size_t count );
errno_t	_dupenv_s( char** pBuffer, size_t* pSize, const char* name );
size_t	strnlen_s( const char* s, size_t maxCount );
time_t	_mkgmtime( struct tm* t );
#define _time64					time
#define _localtime64			localtime
#define _localtime64_s			localtime_s
#define _localtime32_s			localtime_s	// __time32_t is time_t here
#define _gmtime64_s				gmtime_s
#define _mktime64				mktime
#define _mkgmtime64				_mkgmtime
typedef time_t					__time64_t;
typedef time_t					__time32_t;

#ifdef __cplusplus
extern "C++" {
// Array overloads of the *_s functions (MSVC deduces the size from the array).
template <size_t N> inline errno_t strcpy_s( char (&dst)[N], const char* src )					{ return strcpy_s( dst, N, src ); }
template <size_t N> inline errno_t strncpy_s( char (&dst)[N], const char* src, size_t count )	{ return strncpy_s( dst, N, src, count ); }
template <size_t N> inline errno_t strcat_s( char (&dst)[N], const char* src )					{ return strcat_s( dst, N, src ); }
template <size_t N> inline errno_t strncat_s( char (&dst)[N], const char* src, size_t count )	{ return strncat_s( dst, N, src, count ); }
template <size_t N> inline int vsprintf_s( char (&dst)[N], const char* fmt, va_list args )		{ return vsprintf_s( dst, N, fmt, args ); }
template <size_t N> inline int _vsnprintf_s( char (&dst)[N], size_t count, const char* fmt, va_list args ) { return _vsnprintf_s( dst, N, count, fmt, args ); }
template <size_t N> inline errno_t _itoa_s( int value, char (&buf)[N], int radix )				{ return _itoa_s( value, buf, N, radix ); }
template <size_t N> inline errno_t _i64toa_s( long long value, char (&buf)[N], int radix )		{ return _i64toa_s( value, buf, N, radix ); }
template <size_t N> inline errno_t _strlwr_s( char (&s)[N] )									{ NtlStrLwr( s ); return 0; }
template <size_t N> inline errno_t _strupr_s( char (&s)[N] )									{ NtlStrUpr( s ); return 0; }
template <size_t N, typename... Args> inline int sprintf_s( char (&dst)[N], const char* fmt, Args... args )
{
	return sprintf_s( dst, N, fmt, args... );
}
template <size_t N, typename... Args> inline int _snprintf_s( char (&dst)[N], size_t count, const char* fmt, Args... args )
{
	return _snprintf_s( dst, N, count, fmt, args... );
}
}
#endif

//-----------------------------------------------------------------------------
// io.h / share.h / sys/stat.h (low-level file descriptors)
//-----------------------------------------------------------------------------
typedef int						HFILE;
#define HFILE_ERROR				((HFILE)-1)
#define _O_RDONLY				O_RDONLY
#define _O_WRONLY				O_WRONLY
#define _O_RDWR					O_RDWR
#define _O_APPEND				O_APPEND
#define _O_CREAT				O_CREAT
#define _O_TRUNC				O_TRUNC
#define _O_EXCL					O_EXCL
#define _O_BINARY				0
#define _O_TEXT					0
#define _O_NOINHERIT			O_CLOEXEC
#define _O_SEQUENTIAL			0
#define _O_RANDOM				0
#define _SH_DENYRW				0x10
#define _SH_DENYWR				0x20
#define _SH_DENYRD				0x30
#define _SH_DENYNO				0x40
#define _S_IREAD				S_IRUSR
#define _S_IWRITE				S_IWUSR
#define _S_IFDIR				S_IFDIR
#define _S_IFREG				S_IFREG
errno_t	_sopen_s( int* pfh, const char* name, int oflag, int shflag, int pmode );	// sharing flags are ignored
#define	_tsopen_s				_sopen_s
int		_open( const char* name, int oflag, ... );
#define	_close					close
#define	_read					read
#define	_write					write
#define	_lseek					lseek
#define	_lseeki64				lseek
#define	_tell(fd)				lseek((fd), 0, SEEK_CUR)
#define	_telli64(fd)			lseek((fd), 0, SEEK_CUR)
#define	_commit					fsync
#define	_fdopen					fdopen
#define	_dup					dup
#define	_dup2					dup2
long	_filelength( int fd );

//-----------------------------------------------------------------------------
// tchar.h (CharacterSet=MultiByte: TCHAR is char)
//-----------------------------------------------------------------------------
#define _T(x)			x
#define _TEXT(x)		x
#define TEXT(x)			x
#define __T(x)			x
#define _tmain			main
#define _tcslen			strlen
#define _tcscpy			strcpy
#define _tcscpy_s		strcpy_s
#define _tcsncpy		strncpy
#define _tcsncpy_s		strncpy_s
#define _tcscat			strcat
#define _tcscat_s		strcat_s
#define _tcscmp			strcmp
#define _tcsicmp		strcasecmp
#define _tcsncmp		strncmp
#define _tcsnicmp		strncasecmp
#define _tcschr			strchr
#define _tcsrchr		strrchr
#define _tcsstr			strstr
#define _tcstok			strtok
#define _tcstok_s		strtok_r
#define _tcsdup			strdup
#define _tcstol			strtol
#define _tcstoul		strtoul
#define _tcstod			strtod
#define _ttoi			atoi
#define _ttol			atol
#define _tstoi			atoi
#define _ttoi64			_atoi64
#define _stprintf		sprintf
#define _stprintf_s		sprintf_s
#define _sntprintf		snprintf
#define _sntprintf_s	_snprintf_s
#define _vstprintf		vsprintf
#define _vstprintf_s	vsprintf_s
#define _vsntprintf		vsnprintf
#define _tprintf		printf
#define _ftprintf		fprintf
#define _stscanf		sscanf
#define _tfopen			fopen
#define _tfopen_s		fopen_s
#define _tcsftime		strftime
#define _tcslwr			NtlStrLwr
#define _tcsupr			NtlStrUpr
#define _itot			_itoa
#define _itot_s			_itoa_s
#define _istspace		isspace
#define _istdigit		isdigit
#define _istalpha		isalpha
#define _totlower		tolower
#define _totupper		toupper

//-----------------------------------------------------------------------------
// crtdbg.h
//-----------------------------------------------------------------------------
// Like MSVC crtdbg.h: these exist only in _DEBUG builds (Release servers never ran them)
#if defined(_DEBUG)
#define _ASSERT(expr)				assert(expr)
#define _ASSERTE(expr)				assert(expr)
#define _ASSERT_EXPR(expr, msg)		assert(expr)
#else
#define _ASSERT(expr)				((void)0)
#define _ASSERTE(expr)				((void)0)
#define _ASSERT_EXPR(expr, msg)		((void)0)
#endif
#define _CRT_WARN					0
#define _CRT_ERROR					1
#define _CRT_ASSERT					2
#define _CRTDBG_ALLOC_MEM_DF		0x01
#define _CRTDBG_LEAK_CHECK_DF		0x20
#define _CrtSetDbgFlag(f)			(0)
#define _CrtDumpMemoryLeaks()		(0)
#define _CrtSetReportMode(t, m)		(0)
#define _CrtSetBreakAlloc(n)		(0)
#define _CrtCheckMemory()			(1)
#define _RPT0(t, m)					((void)0)
#define _RPT1(t, m, a)				((void)0)
#define _RPT2(t, m, a, b)			((void)0)

//-----------------------------------------------------------------------------
// Interlocked (32-bit LONG like Windows), full barrier like the Win32 versions
//-----------------------------------------------------------------------------
inline LONG InterlockedIncrement( volatile LONG* p )							{ return __atomic_add_fetch( p, 1, __ATOMIC_SEQ_CST ); }
inline LONG InterlockedDecrement( volatile LONG* p )							{ return __atomic_sub_fetch( p, 1, __ATOMIC_SEQ_CST ); }
inline LONG InterlockedExchange( volatile LONG* p, LONG v )						{ return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST ); }
inline LONG InterlockedExchangeAdd( volatile LONG* p, LONG v )					{ return __atomic_fetch_add( p, v, __ATOMIC_SEQ_CST ); }
inline LONG InterlockedCompareExchange( volatile LONG* p, LONG v, LONG cmp )	{ __atomic_compare_exchange_n( p, &cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST ); return cmp; }
inline LONG64 InterlockedIncrement64( volatile LONG64* p )						{ return __atomic_add_fetch( p, 1, __ATOMIC_SEQ_CST ); }
inline LONG64 InterlockedDecrement64( volatile LONG64* p )						{ return __atomic_sub_fetch( p, 1, __ATOMIC_SEQ_CST ); }
inline LONG64 InterlockedExchange64( volatile LONG64* p, LONG64 v )				{ return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST ); }
inline LONG64 InterlockedExchangeAdd64( volatile LONG64* p, LONG64 v )			{ return __atomic_fetch_add( p, v, __ATOMIC_SEQ_CST ); }
inline LONG64 InterlockedCompareExchange64( volatile LONG64* p, LONG64 v, LONG64 cmp ) { __atomic_compare_exchange_n( p, &cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST ); return cmp; }
inline PVOID InterlockedExchangePointer( PVOID volatile* p, PVOID v )			{ return __atomic_exchange_n( p, v, __ATOMIC_SEQ_CST ); }
inline PVOID InterlockedCompareExchangePointer( PVOID volatile* p, PVOID v, PVOID cmp ) { __atomic_compare_exchange_n( p, &cmp, v, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST ); return cmp; }
#ifdef __cplusplus
extern "C++" {
// The code also calls these on DWORD / unsigned counters, which MSVC accepts via LONG casts.
inline LONG InterlockedIncrement( volatile DWORD* p )							{ return InterlockedIncrement( (volatile LONG*)p ); }
inline LONG InterlockedDecrement( volatile DWORD* p )							{ return InterlockedDecrement( (volatile LONG*)p ); }
inline LONG InterlockedExchange( volatile DWORD* p, DWORD v )					{ return InterlockedExchange( (volatile LONG*)p, (LONG)v ); }
inline LONG InterlockedExchangeAdd( volatile DWORD* p, DWORD v )				{ return InterlockedExchangeAdd( (volatile LONG*)p, (LONG)v ); }
inline LONG InterlockedCompareExchange( volatile DWORD* p, DWORD v, DWORD cmp )	{ return InterlockedCompareExchange( (volatile LONG*)p, (LONG)v, (LONG)cmp ); }
}
#endif
#define MemoryBarrier()		__atomic_thread_fence(__ATOMIC_SEQ_CST)
#define YieldProcessor()	__builtin_ia32_pause()

//-----------------------------------------------------------------------------
// Critical sections (recursive, like Win32)
//-----------------------------------------------------------------------------
typedef struct _CRITICAL_SECTION
{
	pthread_mutex_t mutex;
} CRITICAL_SECTION, *LPCRITICAL_SECTION, *PCRITICAL_SECTION;

void	InitializeCriticalSection( LPCRITICAL_SECTION cs );
BOOL	InitializeCriticalSectionAndSpinCount( LPCRITICAL_SECTION cs, DWORD dwSpinCount );
BOOL	InitializeCriticalSectionEx( LPCRITICAL_SECTION cs, DWORD dwSpinCount, DWORD flags );
void	DeleteCriticalSection( LPCRITICAL_SECTION cs );
inline void	EnterCriticalSection( LPCRITICAL_SECTION cs )		{ pthread_mutex_lock( &cs->mutex ); }
inline void	LeaveCriticalSection( LPCRITICAL_SECTION cs )		{ pthread_mutex_unlock( &cs->mutex ); }
inline BOOL	TryEnterCriticalSection( LPCRITICAL_SECTION cs )	{ return pthread_mutex_trylock( &cs->mutex ) == 0; }

//-----------------------------------------------------------------------------
// Time
//-----------------------------------------------------------------------------
DWORD		GetTickCount( void );				// ms since an arbitrary start, wraps at 2^32 like Windows
ULONGLONG	GetTickCount64( void );
DWORD		timeGetTime( void );
#define		timeBeginPeriod(p)		(0)
#define		timeEndPeriod(p)		(0)
#define		TIMERR_NOERROR			0
BOOL		QueryPerformanceCounter( LARGE_INTEGER* pCount );		// nanoseconds
BOOL		QueryPerformanceFrequency( LARGE_INTEGER* pFreq );		// 1e9
void		Sleep( DWORD dwMilliseconds );
DWORD		SleepEx( DWORD dwMilliseconds, BOOL bAlertable );
void		GetLocalTime( LPSYSTEMTIME st );
void		GetSystemTime( LPSYSTEMTIME st );
void		GetSystemTimeAsFileTime( LPFILETIME ft );
BOOL		SystemTimeToFileTime( const SYSTEMTIME* st, LPFILETIME ft );
BOOL		FileTimeToSystemTime( const FILETIME* ft, LPSYSTEMTIME st );
BOOL		FileTimeToLocalFileTime( const FILETIME* ft, LPFILETIME local );
BOOL		LocalFileTimeToFileTime( const FILETIME* local, LPFILETIME ft );
LONG		CompareFileTime( const FILETIME* a, const FILETIME* b );

//-----------------------------------------------------------------------------
// Kernel objects: events, threads, files share HANDLE and CloseHandle
//-----------------------------------------------------------------------------
typedef DWORD (WINAPI *LPTHREAD_START_ROUTINE)( LPVOID lpThreadParameter );
typedef unsigned (__stdcall *_beginthreadex_proc_type)( void* );

#define CREATE_SUSPENDED				0x00000004
#define THREAD_PRIORITY_LOWEST			(-2)
#define THREAD_PRIORITY_BELOW_NORMAL	(-1)
#define THREAD_PRIORITY_NORMAL			0
#define THREAD_PRIORITY_ABOVE_NORMAL	1
#define THREAD_PRIORITY_HIGHEST			2
#define THREAD_PRIORITY_TIME_CRITICAL	15
#define TLS_OUT_OF_INDEXES				((DWORD)0xFFFFFFFF)
#define MAXIMUM_WAIT_OBJECTS			64

BOOL		CloseHandle( HANDLE h );
DWORD		WaitForSingleObject( HANDLE h, DWORD dwMilliseconds );
DWORD		WaitForMultipleObjects( DWORD nCount, const HANDLE* pHandles, BOOL bWaitAll, DWORD dwMilliseconds );
#define	WaitForSingleObjectEx( h, ms, alertable )				WaitForSingleObject( h, ms )	// no APCs on Linux
#define	WaitForMultipleObjectsEx( n, hs, all, ms, alertable )	WaitForMultipleObjects( n, hs, all, ms )

HANDLE		CreateEventA( LPSECURITY_ATTRIBUTES sa, BOOL bManualReset, BOOL bInitialState, LPCSTR name );
#define		CreateEvent		CreateEventA
BOOL		SetEvent( HANDLE h );
BOOL		ResetEvent( HANDLE h );

HANDLE		CreateThread( LPSECURITY_ATTRIBUTES sa, SIZE_T stackSize, LPTHREAD_START_ROUTINE start, LPVOID param, DWORD flags, LPDWORD pThreadId );
uintptr_t	_beginthreadex( void* security, unsigned stackSize, _beginthreadex_proc_type start, void* arg, unsigned flags, unsigned* pThreadId );
void		_endthreadex( unsigned retval );
#define	_endthread()	_endthreadex( 0 )
void		ExitThread( DWORD dwExitCode );
DWORD		ResumeThread( HANDLE hThread );
BOOL		TerminateThread( HANDLE hThread, DWORD dwExitCode );	// not supported on POSIX: logs and returns FALSE
BOOL		GetExitCodeThread( HANDLE hThread, LPDWORD pExitCode );
BOOL		SetThreadPriority( HANDLE hThread, int priority );		// accepted and ignored
HANDLE		GetCurrentThread( void );								// pseudo handle, like Windows
DWORD		GetCurrentThreadId( void );
DWORD		GetCurrentProcessId( void );
HANDLE		GetCurrentProcess( void );
BOOL		SwitchToThread( void );
DWORD_PTR	SetThreadAffinityMask( HANDLE hThread, DWORD_PTR mask );

DWORD		TlsAlloc( void );
BOOL		TlsFree( DWORD index );
LPVOID		TlsGetValue( DWORD index );
BOOL		TlsSetValue( DWORD index, LPVOID value );

//-----------------------------------------------------------------------------
// Files (narrow paths; '\\' is accepted and mapped to '/')
//-----------------------------------------------------------------------------
#define GENERIC_READ					0x80000000
#define GENERIC_WRITE					0x40000000
#define FILE_SHARE_READ					0x00000001
#define FILE_SHARE_WRITE				0x00000002
#define FILE_SHARE_DELETE				0x00000004
#define CREATE_NEW						1
#define CREATE_ALWAYS					2
#define OPEN_EXISTING					3
#define OPEN_ALWAYS						4
#define TRUNCATE_EXISTING				5
#define FILE_ATTRIBUTE_READONLY			0x00000001
#define FILE_ATTRIBUTE_HIDDEN			0x00000002
#define FILE_ATTRIBUTE_SYSTEM			0x00000004
#define FILE_ATTRIBUTE_DIRECTORY		0x00000010
#define FILE_ATTRIBUTE_ARCHIVE			0x00000020
#define FILE_ATTRIBUTE_NORMAL			0x00000080
#define FILE_FLAG_SEQUENTIAL_SCAN		0x08000000
#define FILE_FLAG_OVERLAPPED			0x40000000
#define FILE_FLAG_WRITE_THROUGH			0x80000000
#define FILE_BEGIN						0
#define FILE_CURRENT					1
#define FILE_END						2
#define MOVEFILE_REPLACE_EXISTING		0x00000001
#define MOVEFILE_COPY_ALLOWED			0x00000002
#define MOVEFILE_WRITE_THROUGH			0x00000008

typedef struct _WIN32_FIND_DATAA
{
	DWORD dwFileAttributes;
	FILETIME ftCreationTime;
	FILETIME ftLastAccessTime;
	FILETIME ftLastWriteTime;
	DWORD nFileSizeHigh;
	DWORD nFileSizeLow;
	DWORD dwReserved0;
	DWORD dwReserved1;
	CHAR cFileName[MAX_PATH];
	CHAR cAlternateFileName[14];
} WIN32_FIND_DATAA, WIN32_FIND_DATA, *PWIN32_FIND_DATAA, *LPWIN32_FIND_DATAA, *PWIN32_FIND_DATA, *LPWIN32_FIND_DATA;

HANDLE	CreateFileA( LPCSTR name, DWORD access, DWORD share, LPSECURITY_ATTRIBUTES sa, DWORD disposition, DWORD flags, HANDLE hTemplate );
#define	CreateFile		CreateFileA
BOOL	ReadFile( HANDLE h, LPVOID buf, DWORD toRead, LPDWORD pRead, LPOVERLAPPED ov );
BOOL	WriteFile( HANDLE h, LPCVOID buf, DWORD toWrite, LPDWORD pWritten, LPOVERLAPPED ov );
BOOL	FlushFileBuffers( HANDLE h );
DWORD	GetFileSize( HANDLE h, LPDWORD pHigh );
BOOL	GetFileSizeEx( HANDLE h, PLARGE_INTEGER pSize );
DWORD	SetFilePointer( HANDLE h, LONG distance, PLONG pDistanceHigh, DWORD method );
BOOL	SetFilePointerEx( HANDLE h, LARGE_INTEGER distance, PLARGE_INTEGER pNewPos, DWORD method );
BOOL	SetEndOfFile( HANDLE h );

DWORD	GetFileAttributesA( LPCSTR path );
#define	GetFileAttributes		GetFileAttributesA
BOOL	CreateDirectoryA( LPCSTR path, LPSECURITY_ATTRIBUTES sa );
#define	CreateDirectory			CreateDirectoryA
BOOL	RemoveDirectoryA( LPCSTR path );
#define	RemoveDirectory			RemoveDirectoryA
BOOL	DeleteFileA( LPCSTR path );
#define	DeleteFile				DeleteFileA
BOOL	CopyFileA( LPCSTR src, LPCSTR dst, BOOL bFailIfExists );
#define	CopyFile				CopyFileA
BOOL	MoveFileA( LPCSTR src, LPCSTR dst );
#define	MoveFile				MoveFileA
BOOL	MoveFileExA( LPCSTR src, LPCSTR dst, DWORD flags );
#define	MoveFileEx				MoveFileExA
HANDLE	FindFirstFileA( LPCSTR pattern, LPWIN32_FIND_DATAA data );
#define	FindFirstFile			FindFirstFileA
BOOL	FindNextFileA( HANDLE h, LPWIN32_FIND_DATAA data );
#define	FindNextFile			FindNextFileA
BOOL	FindClose( HANDLE h );
DWORD	GetCurrentDirectoryA( DWORD size, LPSTR buf );
#define	GetCurrentDirectory		GetCurrentDirectoryA
BOOL	SetCurrentDirectoryA( LPCSTR path );
#define	SetCurrentDirectory		SetCurrentDirectoryA
DWORD	GetModuleFileNameA( HMODULE hModule, LPSTR buf, DWORD size );
#define	GetModuleFileName		GetModuleFileNameA
DWORD	GetFullPathNameA( LPCSTR path, DWORD size, LPSTR buf, LPSTR* pFilePart );
#define	GetFullPathName			GetFullPathNameA
BOOL	PathFileExistsA( LPCSTR path );
#define	PathFileExists			PathFileExistsA

// Path helper: '\\' -> '/' (Windows-style relative paths in INI files keep working)
const char*	NtlPlatformNormalizePath( const char* in, char* out, size_t outSize );

//-----------------------------------------------------------------------------
// INI files (same semantics as the Win32 profile API, case-insensitive keys)
//-----------------------------------------------------------------------------
DWORD	GetPrivateProfileStringA( LPCSTR section, LPCSTR key, LPCSTR def, LPSTR out, DWORD size, LPCSTR file );
#define	GetPrivateProfileString		GetPrivateProfileStringA
UINT	GetPrivateProfileIntA( LPCSTR section, LPCSTR key, INT def, LPCSTR file );
#define	GetPrivateProfileInt		GetPrivateProfileIntA
DWORD	GetPrivateProfileSectionA( LPCSTR section, LPSTR out, DWORD size, LPCSTR file );
#define	GetPrivateProfileSection	GetPrivateProfileSectionA
BOOL	WritePrivateProfileStringA( LPCSTR section, LPCSTR key, LPCSTR value, LPCSTR file );
#define	WritePrivateProfileString	WritePrivateProfileStringA

//-----------------------------------------------------------------------------
// System / process / debug output
//-----------------------------------------------------------------------------
void	GetSystemInfo( LPSYSTEM_INFO info );
void	GetNativeSystemInfo( LPSYSTEM_INFO info );
BOOL	GlobalMemoryStatusEx( LPMEMORYSTATUSEX status );
void	OutputDebugStringA( LPCSTR text );
#define	OutputDebugString		OutputDebugStringA
int		MessageBoxA( HWND hWnd, LPCSTR text, LPCSTR caption, UINT type );	// prints to stderr
int		MessageBoxW( HWND hWnd, LPCWSTR text, LPCWSTR caption, UINT type );	// UTF-8 to stderr
#define	MessageBox				MessageBoxA
#define	MB_OK					0x00000000L
#define	MB_ICONERROR			0x00000010L
#define	MB_ICONWARNING			0x00000030L
#define	MB_ICONINFORMATION		0x00000040L
void	ExitProcess( UINT uExitCode );
BOOL	SetConsoleTitleA( LPCSTR title );
#define	SetConsoleTitle			SetConsoleTitleA

//-----------------------------------------------------------------------------
// Winsock basics (IOCP is ported separately in NtlNetwork, phase L3)
//-----------------------------------------------------------------------------
typedef int						SOCKET;
typedef struct sockaddr			SOCKADDR;
typedef struct sockaddr*		PSOCKADDR;
typedef struct sockaddr*		LPSOCKADDR;
typedef struct sockaddr_in		SOCKADDR_IN;
typedef struct sockaddr_in*		PSOCKADDR_IN;
typedef struct sockaddr_in*		LPSOCKADDR_IN;
typedef struct sockaddr_in6		SOCKADDR_IN6;
typedef struct sockaddr_storage	SOCKADDR_STORAGE;
typedef struct in_addr			IN_ADDR;
typedef struct hostent			HOSTENT;
typedef struct linger			LINGER;
typedef struct timeval			TIMEVAL;
#define INVALID_SOCKET			(-1)
#define SOCKET_ERROR			(-1)
#define SD_RECEIVE				SHUT_RD
#define SD_SEND					SHUT_WR
#define SD_BOTH					SHUT_RDWR
#define closesocket				close
#define ioctlsocket				ioctl
#define WSAGetLastError()		(errno)
#define WSASetLastError(e)		(errno = (e))
#define WSAEWOULDBLOCK			EWOULDBLOCK
#define WSAEINPROGRESS			EINPROGRESS
#define WSAEALREADY				EALREADY
#define WSAECONNRESET			ECONNRESET
#define WSAECONNABORTED			ECONNABORTED
#define WSAECONNREFUSED			ECONNREFUSED
#define WSAENOTCONN				ENOTCONN
#define WSAETIMEDOUT			ETIMEDOUT
#define WSAEINTR				EINTR
#define WSAEADDRINUSE			EADDRINUSE
#define WSAEISCONN				EISCONN
#define WSAENOBUFS				ENOBUFS
#define WSAEMSGSIZE				EMSGSIZE
#define WSAESHUTDOWN			ESHUTDOWN
#define WSAEINVAL				EINVAL
#define WSA_IO_PENDING			ERROR_IO_PENDING
#define MAKEWORD_WSA(a, b)		MAKEWORD(a, b)
typedef struct WSAData
{
	WORD wVersion;
	WORD wHighVersion;
	char szDescription[257];
	char szSystemStatus[129];
	unsigned short iMaxSockets;
	unsigned short iMaxUdpDg;
	char* lpVendorInfo;
} WSADATA, *LPWSADATA;
inline int WSAStartup( WORD wVersion, LPWSADATA data ) { if ( data ) { memset( data, 0, sizeof( *data ) ); data->wVersion = wVersion; data->wHighVersion = wVersion; } return 0; }
inline int WSACleanup( void ) { return 0; }
typedef struct _WSABUF
{
	ULONG len;
	char* buf;
} WSABUF, *LPWSABUF;

#ifdef __cplusplus
#	include "NtlWide.h"
#endif

// ---- oleauto.h: BSTR (length-prefixed UTF-16 string), used by the table XML loader ----
#ifdef __cplusplus
typedef WCHAR OLECHAR;
typedef OLECHAR* BSTR;
typedef const OLECHAR* LPCOLESTR;
typedef OLECHAR* LPOLESTR;
BSTR SysAllocString( const OLECHAR* psz );
BSTR SysAllocStringLen( const OLECHAR* pch, UINT cch );
void SysFreeString( BSTR bstr );
UINT SysStringLen( BSTR bstr );
#endif

#include "NtlPlatformLinuxCrt.h"	// CRT/Win32 batch 2 (paths, scanf_s, file attributes, system info)
#include "NtlPlatformLinuxNet.h"	// L3 network: epoll engine behind NtlNetwork (NtlNetPort, NtlNetRecv/Send/Accept)

// POSIX macros whose names the project uses for its own constants
// (NtlSkillPreset::NAME_MAX, eRESULT::R_OK, ...). Use 0/2/4 with access().
#undef R_OK
#undef W_OK
#undef X_OK
#undef F_OK
#undef NAME_MAX

#endif // _NTL_PLATFORM_LINUX_H_
