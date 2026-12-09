//*****************************************************************************
// NtlPlatformLinux.cpp - POSIX implementation of NtlPlatformLinux.h
// Compiled only on non-Windows builds.
//*****************************************************************************
#if !defined(_WIN32)

#include "NtlPlatform.h"

#include <condition_variable>
#include <mutex>
#include <thread>
#include <atomic>
#include <functional>
#include <chrono>
#include <string>
#include <vector>
#include <map>
#include <fstream>
#include <sstream>

#include <dirent.h>
#include <sys/mman.h>
#include <fnmatch.h>
#include <sys/syscall.h>
#include <sys/sysinfo.h>
#include <limits.h>

//=============================================================================
// Last error
//=============================================================================
static thread_local DWORD s_dwLastError = 0;

DWORD GetLastError( void )				{ return s_dwLastError; }
void SetLastError( DWORD dwErrCode )	{ s_dwLastError = dwErrCode; }

static DWORD ErrnoToWin32( int e )
{
	switch ( e )
	{
	case 0:			return ERROR_SUCCESS;
	case ENOENT:	return ERROR_FILE_NOT_FOUND;
	case ENOTDIR:	return ERROR_PATH_NOT_FOUND;
	case EACCES:
	case EPERM:		return ERROR_ACCESS_DENIED;
	case EBADF:		return ERROR_INVALID_HANDLE;
	case ENOMEM:	return ERROR_NOT_ENOUGH_MEMORY;
	case EEXIST:	return ERROR_ALREADY_EXISTS;
	case EINVAL:	return ERROR_INVALID_PARAMETER;
	default:		return (DWORD)( 0x20000000 | (unsigned)e );	// customer bit: raw errno
	}
}

static void SetLastErrorFromErrno( void ) { s_dwLastError = ErrnoToWin32( errno ); }

//=============================================================================
// Narrow string CRT
//=============================================================================
char* NtlStrLwr( char* s ) { for ( char* p = s; p && *p; ++p ) *p = (char)tolower( (unsigned char)*p ); return s; }
char* NtlStrUpr( char* s ) { for ( char* p = s; p && *p; ++p ) *p = (char)toupper( (unsigned char)*p ); return s; }

static char* NtlUnsignedToA( unsigned long long v, char* buf, int radix, bool negative )
{
	char tmp[72];
	int n = 0;
	if ( radix < 2 || radix > 36 ) radix = 10;
	do { int d = (int)( v % (unsigned)radix ); tmp[n++] = (char)( d < 10 ? '0' + d : 'a' + d - 10 ); v /= (unsigned)radix; } while ( v );
	char* p = buf;
	if ( negative ) *p++ = '-';
	while ( n ) *p++ = tmp[--n];
	*p = '\0';
	return buf;
}

static char* NtlSignedToA( long long v, char* buf, int radix )
{
	if ( radix == 10 && v < 0 )
		return NtlUnsignedToA( 0ULL - (unsigned long long)v, buf, radix, true );
	return NtlUnsignedToA( (unsigned long long)v, buf, radix, false );
}

char* _itoa( int value, char* buf, int radix )							{ return radix == 10 ? NtlSignedToA( value, buf, radix ) : NtlUnsignedToA( (unsigned int)value, buf, radix, false ); }
char* _ltoa( long value, char* buf, int radix )							{ return radix == 10 ? NtlSignedToA( value, buf, radix ) : NtlUnsignedToA( (unsigned long)value, buf, radix, false ); }
char* _ultoa( unsigned long value, char* buf, int radix )				{ return NtlUnsignedToA( value, buf, radix, false ); }
char* _i64toa( long long value, char* buf, int radix )					{ return NtlSignedToA( value, buf, radix ); }
char* _ui64toa( unsigned long long value, char* buf, int radix )		{ return NtlUnsignedToA( value, buf, radix, false ); }

static errno_t NtlToAs( const char* tmp, char* buf, size_t size )
{
	if ( !buf || size == 0 ) return EINVAL;
	size_t len = strlen( tmp );
	if ( len + 1 > size ) { buf[0] = '\0'; return ERANGE; }
	memcpy( buf, tmp, len + 1 );
	return 0;
}
errno_t _itoa_s( int value, char* buf, size_t size, int radix )						{ char t[72]; _itoa( value, t, radix ); return NtlToAs( t, buf, size ); }
errno_t _i64toa_s( long long value, char* buf, size_t size, int radix )				{ char t[72]; _i64toa( value, t, radix ); return NtlToAs( t, buf, size ); }
errno_t _ui64toa_s( unsigned long long value, char* buf, size_t size, int radix )	{ char t[72]; _ui64toa( value, t, radix ); return NtlToAs( t, buf, size ); }

// MSVC *_s semantics: invalid parameters return an error and leave dst empty.
// MSVC would also invoke the invalid parameter handler (crash by default); we
// do not crash, but report it to stderr so the bug is visible.
static void NtlInvalidParameter( const char* func )
{
	fprintf( stderr, "[NtlPlatform] %s: invalid parameter or buffer too small\n", func );
}

errno_t strcpy_s( char* dst, size_t size, const char* src )
{
	if ( !dst || size == 0 ) { NtlInvalidParameter( "strcpy_s" ); return EINVAL; }
	if ( !src ) { dst[0] = '\0'; NtlInvalidParameter( "strcpy_s" ); return EINVAL; }
	size_t len = strlen( src );
	if ( len >= size ) { dst[0] = '\0'; NtlInvalidParameter( "strcpy_s" ); return ERANGE; }
	memcpy( dst, src, len + 1 );
	return 0;
}

errno_t strncpy_s( char* dst, size_t size, const char* src, size_t count )
{
	if ( !dst || size == 0 ) { NtlInvalidParameter( "strncpy_s" ); return EINVAL; }
	if ( !src ) { dst[0] = '\0'; return count == 0 ? 0 : EINVAL; }
	size_t len = strnlen( src, count == _TRUNCATE ? size : count );
	if ( count == _TRUNCATE )
	{
		if ( len >= size ) { memcpy( dst, src, size - 1 ); dst[size - 1] = '\0'; return STRUNCATE; }
	}
	else if ( len >= size ) { dst[0] = '\0'; NtlInvalidParameter( "strncpy_s" ); return ERANGE; }
	memcpy( dst, src, len );
	dst[len] = '\0';
	return 0;
}

errno_t strcat_s( char* dst, size_t size, const char* src )
{
	if ( !dst || size == 0 ) { NtlInvalidParameter( "strcat_s" ); return EINVAL; }
	size_t cur = strnlen( dst, size );
	if ( cur == size ) { dst[0] = '\0'; NtlInvalidParameter( "strcat_s" ); return EINVAL; }
	return strcpy_s( dst + cur, size - cur, src ? src : "" ) == 0 ? 0 : ( dst[0] = '\0', ERANGE );
}

errno_t strncat_s( char* dst, size_t size, const char* src, size_t count )
{
	if ( !dst || size == 0 ) { NtlInvalidParameter( "strncat_s" ); return EINVAL; }
	size_t cur = strnlen( dst, size );
	if ( cur == size ) { dst[0] = '\0'; NtlInvalidParameter( "strncat_s" ); return EINVAL; }
	errno_t r = strncpy_s( dst + cur, size - cur, src, count );
	if ( r != 0 && r != STRUNCATE ) dst[0] = '\0';
	return r;
}

int vsprintf_s( char* dst, size_t size, const char* fmt, va_list args )
{
	if ( !dst || size == 0 || !fmt ) { NtlInvalidParameter( "vsprintf_s" ); return -1; }
	int n = vsnprintf( dst, size, fmt, args );
	if ( n < 0 || (size_t)n >= size ) { dst[0] = '\0'; NtlInvalidParameter( "vsprintf_s" ); return -1; }
	return n;
}

int sprintf_s( char* dst, size_t size, const char* fmt, ... )
{
	va_list args;
	va_start( args, fmt );
	int n = vsprintf_s( dst, size, fmt, args );
	va_end( args );
	return n;
}

int _vsnprintf_s( char* dst, size_t size, size_t count, const char* fmt, va_list args )
{
	if ( !dst || size == 0 || !fmt ) { NtlInvalidParameter( "_vsnprintf_s" ); return -1; }
	size_t limit = ( count == _TRUNCATE || count >= size ) ? size : count + 1;
	int n = vsnprintf( dst, limit, fmt, args );
	if ( n < 0 ) { dst[0] = '\0'; return -1; }
	if ( (size_t)n >= limit )
	{
		if ( count == _TRUNCATE || count < size ) return -1;	// truncated: MSVC returns -1, buffer holds the truncated text
		dst[0] = '\0';
		NtlInvalidParameter( "_vsnprintf_s" );
		return -1;
	}
	return n;
}

int _snprintf_s( char* dst, size_t size, size_t count, const char* fmt, ... )
{
	va_list args;
	va_start( args, fmt );
	int n = _vsnprintf_s( dst, size, count, fmt, args );
	va_end( args );
	return n;
}

errno_t fopen_s( FILE** ppFile, const char* name, const char* mode )
{
	if ( !ppFile ) return EINVAL;
	*ppFile = NULL;
	if ( !name || !mode ) return EINVAL;
	char path[PATH_MAX];
	NtlPlatformNormalizePath( name, path, sizeof( path ) );
	// MSVC modes may carry 't' (text) and ccs=..., which glibc does not know.
	char m[16];
	size_t j = 0;
	for ( const char* p = mode; *p && *p != ',' && j + 1 < sizeof( m ); ++p )
		if ( *p != 't' && *p != ' ' ) m[j++] = *p;
	m[j] = '\0';
	*ppFile = fopen( path, m );
	return *ppFile ? 0 : errno;
}

errno_t localtime_s( struct tm* out, const time_t* t )	{ return ( out && t && localtime_r( t, out ) ) ? 0 : EINVAL; }
errno_t gmtime_s( struct tm* out, const time_t* t )		{ return ( out && t && gmtime_r( t, out ) ) ? 0 : EINVAL; }
time_t _mkgmtime( struct tm* t )						{ return timegm( t ); }

errno_t memcpy_s( void* dst, size_t dstSize, const void* src, size_t count )
{
	if ( count == 0 ) return 0;
	if ( !dst || !src || count > dstSize ) { if ( dst ) memset( dst, 0, dstSize ); NtlInvalidParameter( "memcpy_s" ); return dst ? ERANGE : EINVAL; }
	memcpy( dst, src, count );
	return 0;
}

errno_t memmove_s( void* dst, size_t dstSize, const void* src, size_t count )
{
	if ( count == 0 ) return 0;
	if ( !dst || !src || count > dstSize ) { NtlInvalidParameter( "memmove_s" ); return dst ? ERANGE : EINVAL; }
	memmove( dst, src, count );
	return 0;
}

errno_t _dupenv_s( char** pBuffer, size_t* pSize, const char* name )
{
	if ( !pBuffer || !name ) return EINVAL;
	const char* v = getenv( name );
	*pBuffer = v ? strdup( v ) : NULL;
	if ( pSize ) *pSize = v ? strlen( v ) + 1 : 0;
	return 0;
}

size_t strnlen_s( const char* s, size_t maxCount ) { return s ? strnlen( s, maxCount ) : 0; }

//=============================================================================
// Critical sections
//=============================================================================
void InitializeCriticalSection( LPCRITICAL_SECTION cs )
{
	pthread_mutexattr_t attr;
	pthread_mutexattr_init( &attr );
	pthread_mutexattr_settype( &attr, PTHREAD_MUTEX_RECURSIVE );
	pthread_mutex_init( &cs->mutex, &attr );
	pthread_mutexattr_destroy( &attr );
}

BOOL InitializeCriticalSectionAndSpinCount( LPCRITICAL_SECTION cs, DWORD )	{ InitializeCriticalSection( cs ); return TRUE; }
BOOL InitializeCriticalSectionEx( LPCRITICAL_SECTION cs, DWORD, DWORD )		{ InitializeCriticalSection( cs ); return TRUE; }
void DeleteCriticalSection( LPCRITICAL_SECTION cs )							{ pthread_mutex_destroy( &cs->mutex ); }

//=============================================================================
// Time
//=============================================================================
static uint64_t MonotonicNs( void )
{
	struct timespec ts;
	clock_gettime( CLOCK_MONOTONIC, &ts );
	return (uint64_t)ts.tv_sec * 1000000000ULL + (uint64_t)ts.tv_nsec;
}

ULONGLONG GetTickCount64( void )	{ return MonotonicNs() / 1000000ULL; }
DWORD GetTickCount( void )			{ return (DWORD)GetTickCount64(); }
DWORD timeGetTime( void )			{ return (DWORD)GetTickCount64(); }

BOOL QueryPerformanceCounter( LARGE_INTEGER* pCount )		{ if ( !pCount ) return FALSE; pCount->QuadPart = (LONGLONG)MonotonicNs(); return TRUE; }
BOOL QueryPerformanceFrequency( LARGE_INTEGER* pFreq )		{ if ( !pFreq ) return FALSE; pFreq->QuadPart = 1000000000LL; return TRUE; }

void Sleep( DWORD dwMilliseconds )
{
	if ( dwMilliseconds == 0 ) { sched_yield(); return; }
	struct timespec ts;
	ts.tv_sec = dwMilliseconds / 1000;
	ts.tv_nsec = (long)( dwMilliseconds % 1000 ) * 1000000L;
	while ( nanosleep( &ts, &ts ) == -1 && errno == EINTR ) {}
}

DWORD SleepEx( DWORD dwMilliseconds, BOOL ) { Sleep( dwMilliseconds ); return 0; }

static const uint64_t FILETIME_UNIX_EPOCH = 116444736000000000ULL;	// 1601-01-01 -> 1970-01-01 in 100 ns

static void TmToSystemTime( const struct tm& t, long nsec, LPSYSTEMTIME st )
{
	st->wYear = (WORD)( t.tm_year + 1900 );
	st->wMonth = (WORD)( t.tm_mon + 1 );
	st->wDayOfWeek = (WORD)t.tm_wday;
	st->wDay = (WORD)t.tm_mday;
	st->wHour = (WORD)t.tm_hour;
	st->wMinute = (WORD)t.tm_min;
	st->wSecond = (WORD)t.tm_sec;
	st->wMilliseconds = (WORD)( nsec / 1000000L );
}

void GetLocalTime( LPSYSTEMTIME st )
{
	struct timespec ts;
	clock_gettime( CLOCK_REALTIME, &ts );
	struct tm t;
	localtime_r( &ts.tv_sec, &t );
	TmToSystemTime( t, ts.tv_nsec, st );
}

void GetSystemTime( LPSYSTEMTIME st )
{
	struct timespec ts;
	clock_gettime( CLOCK_REALTIME, &ts );
	struct tm t;
	gmtime_r( &ts.tv_sec, &t );
	TmToSystemTime( t, ts.tv_nsec, st );
}

static void U64ToFileTime( uint64_t v, LPFILETIME ft )	{ ft->dwLowDateTime = (DWORD)v; ft->dwHighDateTime = (DWORD)( v >> 32 ); }
static uint64_t FileTimeToU64( const FILETIME* ft )		{ return ( (uint64_t)ft->dwHighDateTime << 32 ) | ft->dwLowDateTime; }

void GetSystemTimeAsFileTime( LPFILETIME ft )
{
	struct timespec ts;
	clock_gettime( CLOCK_REALTIME, &ts );
	U64ToFileTime( FILETIME_UNIX_EPOCH + (uint64_t)ts.tv_sec * 10000000ULL + (uint64_t)ts.tv_nsec / 100ULL, ft );
}

BOOL SystemTimeToFileTime( const SYSTEMTIME* st, LPFILETIME ft )
{
	if ( !st || !ft ) return FALSE;
	struct tm t;
	memset( &t, 0, sizeof( t ) );
	t.tm_year = st->wYear - 1900;
	t.tm_mon = st->wMonth - 1;
	t.tm_mday = st->wDay;
	t.tm_hour = st->wHour;
	t.tm_min = st->wMinute;
	t.tm_sec = st->wSecond;
	time_t secs = timegm( &t );
	U64ToFileTime( FILETIME_UNIX_EPOCH + (uint64_t)(int64_t)secs * 10000000ULL + (uint64_t)st->wMilliseconds * 10000ULL, ft );
	return TRUE;
}

BOOL FileTimeToSystemTime( const FILETIME* ft, LPSYSTEMTIME st )
{
	if ( !ft || !st ) return FALSE;
	uint64_t v = FileTimeToU64( ft );
	if ( v < FILETIME_UNIX_EPOCH ) return FALSE;
	v -= FILETIME_UNIX_EPOCH;
	time_t secs = (time_t)( v / 10000000ULL );
	long nsec = (long)( ( v % 10000000ULL ) * 100ULL );
	struct tm t;
	gmtime_r( &secs, &t );
	TmToSystemTime( t, nsec, st );
	return TRUE;
}

static int64_t LocalUtcOffsetSeconds( time_t at )
{
	struct tm lt;
	localtime_r( &at, &lt );
	return (int64_t)lt.tm_gmtoff;
}

BOOL FileTimeToLocalFileTime( const FILETIME* ft, LPFILETIME local )
{
	if ( !ft || !local ) return FALSE;
	uint64_t v = FileTimeToU64( ft );
	time_t secs = (time_t)( ( v - FILETIME_UNIX_EPOCH ) / 10000000ULL );
	U64ToFileTime( v + (uint64_t)( LocalUtcOffsetSeconds( secs ) * 10000000LL ), local );
	return TRUE;
}

BOOL LocalFileTimeToFileTime( const FILETIME* local, LPFILETIME ft )
{
	if ( !ft || !local ) return FALSE;
	uint64_t v = FileTimeToU64( local );
	time_t secs = (time_t)( ( v - FILETIME_UNIX_EPOCH ) / 10000000ULL );
	U64ToFileTime( v - (uint64_t)( LocalUtcOffsetSeconds( secs ) * 10000000LL ), ft );
	return TRUE;
}

LONG CompareFileTime( const FILETIME* a, const FILETIME* b )
{
	uint64_t x = FileTimeToU64( a ), y = FileTimeToU64( b );
	return x < y ? -1 : ( x > y ? 1 : 0 );
}

//=============================================================================
// Kernel objects
//=============================================================================
namespace
{
	enum eKOBJ_TYPE { KOBJ_EVENT, KOBJ_THREAD, KOBJ_FILE, KOBJ_FIND, KOBJ_MAPPING };

	struct sKObj
	{
		explicit sKObj( eKOBJ_TYPE t ) : type( t ), refs( 1 ) {}
		virtual ~sKObj() {}
		eKOBJ_TYPE			type;
		std::atomic<int>	refs;
	};

	// Signalable objects (events, threads) share one mutex/condition so that
	// WaitForMultipleObjects can wait on several of them.
	// Never destroyed: detached threads may still signal while the process exits.
	std::mutex&					WaitMutex()	{ static std::mutex* m = new std::mutex; return *m; }
	std::condition_variable&	WaitCond()	{ static std::condition_variable* c = new std::condition_variable; return *c; }

	struct sEvent : sKObj
	{
		sEvent( bool manual, bool initial ) : sKObj( KOBJ_EVENT ), bManual( manual ), bSignaled( initial ) {}
		bool bManual;
		bool bSignaled;
	};

	struct sThread : sKObj
	{
		sThread() : sKObj( KOBJ_THREAD ), bFinished( false ), bStarted( false ), dwExitCode( STILL_ACTIVE ), dwTid( 0 ) {}
		std::thread						thr;
		bool							bFinished;
		bool							bStarted;
		DWORD							dwExitCode;
		std::atomic<DWORD>				dwTid;
		std::function<DWORD()>			fn;
	};

	struct sFile : sKObj
	{
		explicit sFile( int f ) : sKObj( KOBJ_FILE ), fd( f ) {}
		~sFile() { if ( fd >= 0 ) close( fd ); }
		int fd;
	};

	struct sFind : sKObj
	{
		sFind() : sKObj( KOBJ_FIND ), dir( NULL ) {}
		~sFind() { if ( dir ) closedir( dir ); }
		DIR*		dir;
		std::string	folder;
		std::string	pattern;
	};

	// Pseudo handles: GetCurrentThread / GetCurrentProcess
	sKObj* const PSEUDO_CURRENT_THREAD = (sKObj*)(intptr_t)-2;
	sKObj* const PSEUDO_CURRENT_PROCESS = (sKObj*)(intptr_t)-1;

	bool IsRealHandle( HANDLE h )
	{
		return h != NULL && h != INVALID_HANDLE_VALUE && h != (HANDLE)PSEUDO_CURRENT_THREAD;
	}

	// Signaled? Consumes auto-reset events when bConsume (caller holds WaitMutex()).
	bool IsSignaledLocked( sKObj* o, bool bConsume )
	{
		if ( o->type == KOBJ_EVENT )
		{
			sEvent* e = (sEvent*)o;
			if ( !e->bSignaled ) return false;
			if ( bConsume && !e->bManual ) e->bSignaled = false;
			return true;
		}
		if ( o->type == KOBJ_THREAD )
			return ( (sThread*)o )->bFinished;
		return true;
	}

	thread_local DWORD t_dwTid = 0;
}

// Drops one reference; the caller holds WaitMutex(). Returns the object to
// delete outside the lock (NULL if still referenced).
static sKObj* ReleaseKObjLocked( sKObj* o )
{
	if ( o->refs.fetch_sub( 1 ) != 1 )
		return NULL;
	if ( o->type == KOBJ_THREAD )
	{
		// Windows: closing a thread handle never waits for the thread. The last
		// reference may also be dropped by the thread itself when it ends.
		sThread* t = (sThread*)o;
		if ( t->thr.joinable() ) t->thr.detach();
	}
	return o;
}

// Reference counting goes through WaitMutex() so that an object being waited on
// stays alive until the wait ends, like a Windows kernel object.
static void ReleaseKObj( sKObj* o )
{
	sKObj* dead;
	{
		std::lock_guard<std::mutex> lock( WaitMutex() );
		dead = ReleaseKObjLocked( o );
	}
	delete dead;
}

BOOL CloseHandle( HANDLE h )
{
	if ( !IsRealHandle( h ) || h == (HANDLE)PSEUDO_CURRENT_PROCESS ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	ReleaseKObj( (sKObj*)h );
	return TRUE;
}

DWORD WaitForMultipleObjects( DWORD nCount, const HANDLE* pHandles, BOOL bWaitAll, DWORD dwMilliseconds )
{
	if ( nCount == 0 || nCount > MAXIMUM_WAIT_OBJECTS || !pHandles ) { SetLastError( ERROR_INVALID_PARAMETER ); return WAIT_FAILED; }
	for ( DWORD i = 0; i < nCount; ++i )
		if ( !IsRealHandle( pHandles[i] ) ) { SetLastError( ERROR_INVALID_HANDLE ); return WAIT_FAILED; }

	std::unique_lock<std::mutex> lock( WaitMutex() );

	// Hold a reference on every object for the whole wait (see ReleaseKObj).
	for ( DWORD i = 0; i < nCount; ++i ) ( (sKObj*)pHandles[i] )->refs.fetch_add( 1 );
	struct sWaitRefs
	{
		DWORD n; const HANDLE* h; std::unique_lock<std::mutex>& lk;
		~sWaitRefs()
		{
			std::vector<sKObj*> dead;
			if ( !lk.owns_lock() ) lk.lock();
			for ( DWORD i = 0; i < n; ++i ) if ( sKObj* d = ReleaseKObjLocked( (sKObj*)h[i] ) ) dead.push_back( d );
			lk.unlock();
			for ( size_t i = 0; i < dead.size(); ++i ) delete dead[i];
		}
	} waitRefs = { nCount, pHandles, lock };

	auto ready = [&]( DWORD& idx ) -> bool
	{
		if ( bWaitAll )
		{
			for ( DWORD i = 0; i < nCount; ++i )
				if ( !IsSignaledLocked( (sKObj*)pHandles[i], false ) ) return false;
			for ( DWORD i = 0; i < nCount; ++i )
				IsSignaledLocked( (sKObj*)pHandles[i], true );
			idx = 0;
			return true;
		}
		for ( DWORD i = 0; i < nCount; ++i )
			if ( IsSignaledLocked( (sKObj*)pHandles[i], true ) ) { idx = i; return true; }
		return false;
	};

	DWORD idx = 0;
	if ( dwMilliseconds == INFINITE )
	{
		while ( !ready( idx ) ) WaitCond().wait( lock );
		return WAIT_OBJECT_0 + idx;
	}

	auto deadline = std::chrono::steady_clock::now() + std::chrono::milliseconds( dwMilliseconds );
	while ( !ready( idx ) )
	{
		if ( WaitCond().wait_until( lock, deadline ) == std::cv_status::timeout )
			return ready( idx ) ? WAIT_OBJECT_0 + idx : WAIT_TIMEOUT;
	}
	return WAIT_OBJECT_0 + idx;
}

DWORD WaitForSingleObject( HANDLE h, DWORD dwMilliseconds )
{
	return WaitForMultipleObjects( 1, &h, TRUE, dwMilliseconds );
}

HANDLE CreateEventA( LPSECURITY_ATTRIBUTES, BOOL bManualReset, BOOL bInitialState, LPCSTR name )
{
	if ( name && *name )
		fprintf( stderr, "[NtlPlatform] CreateEvent: named events are not shared between processes on Linux (%s)\n", name );
	return (HANDLE)new sEvent( bManualReset != FALSE, bInitialState != FALSE );
}

BOOL SetEvent( HANDLE h )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_EVENT ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	{
		std::lock_guard<std::mutex> lock( WaitMutex() );
		( (sEvent*)h )->bSignaled = true;
	}
	WaitCond().notify_all();
	return TRUE;
}

BOOL ResetEvent( HANDLE h )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_EVENT ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	std::lock_guard<std::mutex> lock( WaitMutex() );
	( (sEvent*)h )->bSignaled = false;
	return TRUE;
}

DWORD GetCurrentThreadId( void )
{
	if ( t_dwTid == 0 ) t_dwTid = (DWORD)syscall( SYS_gettid );
	return t_dwTid;
}

DWORD GetCurrentProcessId( void )	{ return (DWORD)getpid(); }
HANDLE GetCurrentProcess( void )	{ return (HANDLE)PSEUDO_CURRENT_PROCESS; }
HANDLE GetCurrentThread( void )		{ return (HANDLE)PSEUDO_CURRENT_THREAD; }
BOOL SwitchToThread( void )			{ return sched_yield() == 0; }

static void ThreadEntry( sThread* t )
{
	t->dwTid = GetCurrentThreadId();
	DWORD code = t->fn();
	{
		std::lock_guard<std::mutex> lock( WaitMutex() );
		t->dwExitCode = code;
		t->bFinished = true;
	}
	WaitCond().notify_all();
	ReleaseKObj( t );	// reference held by the running thread
}

static void StartThread( sThread* t )
{
	t->bStarted = true;
	t->refs.fetch_add( 1 );	// the running thread keeps the object alive
	t->thr = std::thread( ThreadEntry, t );
}

HANDLE CreateThread( LPSECURITY_ATTRIBUTES, SIZE_T, LPTHREAD_START_ROUTINE start, LPVOID param, DWORD flags, LPDWORD pThreadId )
{
	if ( !start ) { SetLastError( ERROR_INVALID_PARAMETER ); return NULL; }
	sThread* t = new sThread;
	t->fn = [start, param]() { return start( param ); };
	if ( !( flags & CREATE_SUSPENDED ) ) StartThread( t );
	if ( pThreadId )
	{
		// Windows returns the id at once; wait until the new thread published it.
		while ( t->bStarted && t->dwTid == 0 ) sched_yield();
		*pThreadId = t->dwTid;
	}
	return (HANDLE)t;
}

uintptr_t _beginthreadex( void*, unsigned, _beginthreadex_proc_type start, void* arg, unsigned flags, unsigned* pThreadId )
{
	if ( !start ) { errno = EINVAL; return 0; }
	sThread* t = new sThread;
	t->fn = [start, arg]() { return (DWORD)start( arg ); };
	if ( !( flags & CREATE_SUSPENDED ) ) StartThread( t );
	if ( pThreadId )
	{
		while ( t->bStarted && t->dwTid == 0 ) sched_yield();
		*pThreadId = t->dwTid;
	}
	return (uintptr_t)t;
}

// The thread object reports finished when its function returns. Ending a
// thread from inside (ExitThread/_endthreadex) is not portable; the server only
// calls them as the last statement of the thread function.
void _endthreadex( unsigned ) {}
void ExitThread( DWORD ) {}

DWORD ResumeThread( HANDLE h )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_THREAD ) { SetLastError( ERROR_INVALID_HANDLE ); return (DWORD)-1; }
	sThread* t = (sThread*)h;
	if ( t->bStarted ) return 0;
	StartThread( t );
	return 1;
}

BOOL TerminateThread( HANDLE, DWORD )
{
	fprintf( stderr, "[NtlPlatform] TerminateThread is not supported on Linux\n" );
	SetLastError( ERROR_INVALID_PARAMETER );
	return FALSE;
}

BOOL GetExitCodeThread( HANDLE h, LPDWORD pExitCode )
{
	if ( !pExitCode || !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_THREAD ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	std::lock_guard<std::mutex> lock( WaitMutex() );
	*pExitCode = ( (sThread*)h )->dwExitCode;
	return TRUE;
}

BOOL SetThreadPriority( HANDLE, int ) { return TRUE; }
DWORD_PTR SetThreadAffinityMask( HANDLE, DWORD_PTR mask ) { return mask ? 1 : 0; }

DWORD TlsAlloc( void )
{
	pthread_key_t key;
	if ( pthread_key_create( &key, NULL ) != 0 ) return TLS_OUT_OF_INDEXES;
	return (DWORD)key;
}
BOOL TlsFree( DWORD index )						{ return pthread_key_delete( (pthread_key_t)index ) == 0; }
LPVOID TlsGetValue( DWORD index )				{ return pthread_getspecific( (pthread_key_t)index ); }
BOOL TlsSetValue( DWORD index, LPVOID value )	{ return pthread_setspecific( (pthread_key_t)index, value ) == 0; }

//=============================================================================
// Paths and files
//=============================================================================
// Windows paths are case-insensitive and the data relies on it: the server opens "Table_MOB_Data.rdf" while the
// file is "Table_Mob_Data.rdf" (23 of the 68 GameServer tables differ only by case), scripts and INIs likewise.
// When the exact path does not exist, every component that is missing is looked up case-insensitively in its
// directory (listings cached; a miss rescans once, so files created later are found). The exact path always wins,
// so nothing changes for paths that already match. A path that still does not resolve is returned as given
// (missing tail kept), which is what a create/write needs.
static std::mutex s_mtxCaseDirs;
static std::map< std::string, std::map< std::string, std::string > > s_mapCaseDirs;	// dir -> lower(name) -> name

static std::string LowerAscii( const std::string& s )
{
	std::string r( s );
	for ( size_t i = 0; i < r.size(); ++i ) if ( r[i] >= 'A' && r[i] <= 'Z' ) r[i] = (char)( r[i] - 'A' + 'a' );
	return r;
}

static void ScanCaseDir( const std::string& dir, std::map< std::string, std::string >& names )
{
	names.clear();
	DIR* d = opendir( dir.c_str() );
	if ( !d ) return;
	while ( struct dirent* e = readdir( d ) )
	{
		std::string n( e->d_name );
		if ( n == "." || n == ".." ) continue;
		names.insert( std::make_pair( LowerAscii( n ), n ) );	// first spelling wins if two differ only by case
	}
	closedir( d );
}

static bool CaseLookup( const std::string& dir, const std::string& name, std::string& actual )
{
	const std::string key = LowerAscii( name );
	std::lock_guard< std::mutex > lock( s_mtxCaseDirs );
	std::map< std::string, std::map< std::string, std::string > >::iterator it = s_mapCaseDirs.find( dir );
	bool bFresh = false;
	if ( it == s_mapCaseDirs.end() )
	{
		it = s_mapCaseDirs.insert( std::make_pair( dir, std::map< std::string, std::string >() ) ).first;
		ScanCaseDir( dir, it->second );
		bFresh = true;
	}
	std::map< std::string, std::string >::iterator f = it->second.find( key );
	if ( f == it->second.end() && !bFresh )
	{
		ScanCaseDir( dir, it->second );
		f = it->second.find( key );
	}
	if ( f == it->second.end() ) return false;
	actual = f->second;
	return true;
}

static std::string ResolvePathCase( const std::string& path )
{
	if ( path.empty() || access( path.c_str(), 0 /*F_OK*/ ) == 0 ) return path;
	std::string cur = path[0] == '/' ? "/" : "";
	size_t pos = path[0] == '/' ? 1 : 0;
	while ( pos <= path.size() )
	{
		size_t next = path.find( '/', pos );
		if ( next == std::string::npos ) next = path.size();
		const std::string comp = path.substr( pos, next - pos );
		if ( !comp.empty() )
		{
			const std::string base = cur.empty() ? std::string( "." ) : cur;
			std::string cand = cur.empty() ? comp : ( cur == "/" ? "/" + comp : cur + "/" + comp );
			struct stat st;
			if ( comp != "." && comp != ".." && lstat( cand.c_str(), &st ) != 0 )
			{
				std::string actual;
				if ( !CaseLookup( base, comp, actual ) )
					return cand + path.substr( next );		// not found: keep the rest as given
				cand = cur.empty() ? actual : ( cur == "/" ? "/" + actual : cur + "/" + actual );
			}
			cur = cand;
		}
		if ( next == path.size() ) break;
		pos = next + 1;
	}
	if ( !path.empty() && path[path.size() - 1] == '/' && ( cur.empty() || cur[cur.size() - 1] != '/' ) ) cur += '/';
	return cur;
}

const char* NtlPlatformNormalizePath( const char* in, char* out, size_t outSize )
{
	if ( !out || outSize == 0 ) return in;
	std::string s( in ? in : "" );
	for ( size_t i = 0; i < s.size(); ++i ) if ( s[i] == '\\' ) s[i] = '/';
	s = ResolvePathCase( s );
	size_t n = s.size() < outSize - 1 ? s.size() : outSize - 1;
	memcpy( out, s.data(), n );
	out[n] = '\0';
	return out;
}

static std::string NormPath( const char* p )
{
	std::string s( p ? p : "" );
	for ( size_t i = 0; i < s.size(); ++i ) if ( s[i] == '\\' ) s[i] = '/';
	return ResolvePathCase( s );
}

HANDLE CreateFileA( LPCSTR name, DWORD access, DWORD, LPSECURITY_ATTRIBUTES, DWORD disposition, DWORD, HANDLE )
{
	int flags = 0;
	if ( ( access & GENERIC_READ ) && ( access & GENERIC_WRITE ) ) flags = O_RDWR;
	else if ( access & GENERIC_WRITE ) flags = O_WRONLY;
	else flags = O_RDONLY;
	switch ( disposition )
	{
	case CREATE_NEW:		flags |= O_CREAT | O_EXCL; break;
	case CREATE_ALWAYS:		flags |= O_CREAT | O_TRUNC; break;
	case OPEN_ALWAYS:		flags |= O_CREAT; break;
	case TRUNCATE_EXISTING:	flags |= O_TRUNC; break;
	default:				break;
	}
	int fd = open( NormPath( name ).c_str(), flags | O_CLOEXEC, 0644 );
	if ( fd < 0 ) { SetLastErrorFromErrno(); return INVALID_HANDLE_VALUE; }
	return (HANDLE)new sFile( fd );
}

static sFile* AsFile( HANDLE h )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_FILE ) { SetLastError( ERROR_INVALID_HANDLE ); return NULL; }
	return (sFile*)h;
}

BOOL ReadFile( HANDLE h, LPVOID buf, DWORD toRead, LPDWORD pRead, LPOVERLAPPED )
{
	sFile* f = AsFile( h );
	if ( pRead ) *pRead = 0;
	if ( !f ) return FALSE;
	size_t done = 0;
	while ( done < toRead )
	{
		ssize_t n = read( f->fd, (char*)buf + done, toRead - done );
		if ( n < 0 ) { if ( errno == EINTR ) continue; SetLastErrorFromErrno(); return FALSE; }
		if ( n == 0 ) break;
		done += (size_t)n;
	}
	if ( pRead ) *pRead = (DWORD)done;
	return TRUE;
}

BOOL WriteFile( HANDLE h, LPCVOID buf, DWORD toWrite, LPDWORD pWritten, LPOVERLAPPED )
{
	sFile* f = AsFile( h );
	if ( pWritten ) *pWritten = 0;
	if ( !f ) return FALSE;
	size_t done = 0;
	while ( done < toWrite )
	{
		ssize_t n = write( f->fd, (const char*)buf + done, toWrite - done );
		if ( n < 0 ) { if ( errno == EINTR ) continue; SetLastErrorFromErrno(); return FALSE; }
		done += (size_t)n;
	}
	if ( pWritten ) *pWritten = (DWORD)done;
	return TRUE;
}

BOOL FlushFileBuffers( HANDLE h )	{ sFile* f = AsFile( h ); return f && fsync( f->fd ) == 0; }

BOOL GetFileSizeEx( HANDLE h, PLARGE_INTEGER pSize )
{
	sFile* f = AsFile( h );
	struct stat st;
	if ( !f || !pSize || fstat( f->fd, &st ) != 0 ) return FALSE;
	pSize->QuadPart = (LONGLONG)st.st_size;
	return TRUE;
}

DWORD GetFileSize( HANDLE h, LPDWORD pHigh )
{
	LARGE_INTEGER sz;
	if ( !GetFileSizeEx( h, &sz ) ) return INVALID_FILE_SIZE;
	if ( pHigh ) *pHigh = (DWORD)( (ULONGLONG)sz.QuadPart >> 32 );
	return (DWORD)sz.QuadPart;
}

BOOL SetFilePointerEx( HANDLE h, LARGE_INTEGER distance, PLARGE_INTEGER pNewPos, DWORD method )
{
	sFile* f = AsFile( h );
	if ( !f ) return FALSE;
	int whence = method == FILE_CURRENT ? SEEK_CUR : ( method == FILE_END ? SEEK_END : SEEK_SET );
	off_t r = lseek( f->fd, (off_t)distance.QuadPart, whence );
	if ( r == (off_t)-1 ) { SetLastErrorFromErrno(); return FALSE; }
	if ( pNewPos ) pNewPos->QuadPart = (LONGLONG)r;
	return TRUE;
}

DWORD SetFilePointer( HANDLE h, LONG distance, PLONG pDistanceHigh, DWORD method )
{
	LARGE_INTEGER d, n;
	d.QuadPart = pDistanceHigh ? (LONGLONG)( ( (uint64_t)(uint32_t)*pDistanceHigh << 32 ) | (uint32_t)distance ) : (LONGLONG)distance;
	if ( !SetFilePointerEx( h, d, &n, method ) ) return INVALID_SET_FILE_POINTER;
	if ( pDistanceHigh ) *pDistanceHigh = (LONG)( (ULONGLONG)n.QuadPart >> 32 );
	return (DWORD)n.QuadPart;
}

BOOL SetEndOfFile( HANDLE h )
{
	sFile* f = AsFile( h );
	if ( !f ) return FALSE;
	off_t pos = lseek( f->fd, 0, SEEK_CUR );
	return pos != (off_t)-1 && ftruncate( f->fd, pos ) == 0;
}

static DWORD StatToAttributes( const struct stat& st, const char* name )
{
	DWORD a = 0;
	if ( S_ISDIR( st.st_mode ) ) a |= FILE_ATTRIBUTE_DIRECTORY;
	if ( !( st.st_mode & S_IWUSR ) ) a |= FILE_ATTRIBUTE_READONLY;
	if ( name && name[0] == '.' && strcmp( name, "." ) != 0 && strcmp( name, ".." ) != 0 ) a |= FILE_ATTRIBUTE_HIDDEN;
	return a ? a : FILE_ATTRIBUTE_NORMAL;
}

DWORD GetFileAttributesA( LPCSTR path )
{
	struct stat st;
	if ( stat( NormPath( path ).c_str(), &st ) != 0 ) { SetLastErrorFromErrno(); return INVALID_FILE_ATTRIBUTES; }
	return StatToAttributes( st, NULL );
}

BOOL PathFileExistsA( LPCSTR path )							{ return access( NormPath( path ).c_str(), 0 /*F_OK*/ ) == 0; }
BOOL CreateDirectoryA( LPCSTR path, LPSECURITY_ATTRIBUTES )	{ if ( mkdir( NormPath( path ).c_str(), 0755 ) == 0 ) return TRUE; SetLastErrorFromErrno(); return FALSE; }
BOOL RemoveDirectoryA( LPCSTR path )						{ if ( rmdir( NormPath( path ).c_str() ) == 0 ) return TRUE; SetLastErrorFromErrno(); return FALSE; }
BOOL DeleteFileA( LPCSTR path )								{ if ( unlink( NormPath( path ).c_str() ) == 0 ) return TRUE; SetLastErrorFromErrno(); return FALSE; }

BOOL CopyFileA( LPCSTR src, LPCSTR dst, BOOL bFailIfExists )
{
	std::string d = NormPath( dst );
	if ( bFailIfExists && access( d.c_str(), 0 /*F_OK*/ ) == 0 ) { SetLastError( ERROR_FILE_EXISTS ); return FALSE; }
	std::ifstream in( NormPath( src ).c_str(), std::ios::binary );
	if ( !in ) { SetLastError( ERROR_FILE_NOT_FOUND ); return FALSE; }
	std::ofstream out( d.c_str(), std::ios::binary | std::ios::trunc );
	if ( !out ) { SetLastError( ERROR_ACCESS_DENIED ); return FALSE; }
	out << in.rdbuf();
	return out.good() ? TRUE : FALSE;
}

BOOL MoveFileExA( LPCSTR src, LPCSTR dst, DWORD flags )
{
	std::string s = NormPath( src ), d = NormPath( dst );
	if ( !( flags & MOVEFILE_REPLACE_EXISTING ) && access( d.c_str(), 0 /*F_OK*/ ) == 0 ) { SetLastError( ERROR_ALREADY_EXISTS ); return FALSE; }
	if ( rename( s.c_str(), d.c_str() ) == 0 ) return TRUE;
	if ( errno == EXDEV && ( flags & MOVEFILE_COPY_ALLOWED ) && CopyFileA( src, dst, FALSE ) ) return DeleteFileA( src );
	SetLastErrorFromErrno();
	return FALSE;
}

BOOL MoveFileA( LPCSTR src, LPCSTR dst ) { return MoveFileExA( src, dst, MOVEFILE_COPY_ALLOWED ); }

// Windows matching is case-insensitive and "*.*" matches every name.
static bool FindMatches( const std::string& pattern, const char* name )
{
	if ( pattern == "*" || pattern == "*.*" ) return true;
	return fnmatch( pattern.c_str(), name, FNM_CASEFOLD ) == 0;
}

static bool FillFindData( sFind* f, LPWIN32_FIND_DATAA data )
{
	struct dirent* ent;
	while ( ( ent = readdir( f->dir ) ) != NULL )
	{
		if ( !FindMatches( f->pattern, ent->d_name ) ) continue;
		memset( data, 0, sizeof( *data ) );
		struct stat st;
		std::string full = f->folder + ent->d_name;
		if ( stat( full.c_str(), &st ) == 0 )
		{
			data->dwFileAttributes = StatToAttributes( st, ent->d_name );
			data->nFileSizeLow = (DWORD)( (uint64_t)st.st_size & 0xFFFFFFFFu );
			data->nFileSizeHigh = (DWORD)( (uint64_t)st.st_size >> 32 );
			U64ToFileTime( FILETIME_UNIX_EPOCH + (uint64_t)st.st_mtime * 10000000ULL, &data->ftLastWriteTime );
			data->ftCreationTime = data->ftLastWriteTime;
			U64ToFileTime( FILETIME_UNIX_EPOCH + (uint64_t)st.st_atime * 10000000ULL, &data->ftLastAccessTime );
		}
		else
			data->dwFileAttributes = FILE_ATTRIBUTE_NORMAL;
		strncpy( data->cFileName, ent->d_name, MAX_PATH - 1 );
		return true;
	}
	return false;
}

HANDLE FindFirstFileA( LPCSTR pattern, LPWIN32_FIND_DATAA data )
{
	if ( !pattern || !data ) { SetLastError( ERROR_INVALID_PARAMETER ); return INVALID_HANDLE_VALUE; }
	std::string p = NormPath( pattern );
	size_t slash = p.find_last_of( '/' );
	sFind* f = new sFind;
	f->folder = slash == std::string::npos ? std::string( "./" ) : p.substr( 0, slash + 1 );
	f->pattern = slash == std::string::npos ? p : p.substr( slash + 1 );
	f->dir = opendir( f->folder.c_str() );
	if ( !f->dir ) { SetLastErrorFromErrno(); delete f; return INVALID_HANDLE_VALUE; }
	if ( !FillFindData( f, data ) ) { SetLastError( ERROR_FILE_NOT_FOUND ); delete f; return INVALID_HANDLE_VALUE; }
	return (HANDLE)f;
}

BOOL FindNextFileA( HANDLE h, LPWIN32_FIND_DATAA data )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_FIND ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	if ( FillFindData( (sFind*)h, data ) ) return TRUE;
	SetLastError( ERROR_NO_MORE_FILES );
	return FALSE;
}

BOOL FindClose( HANDLE h )
{
	if ( !IsRealHandle( h ) || ( (sKObj*)h )->type != KOBJ_FIND ) { SetLastError( ERROR_INVALID_HANDLE ); return FALSE; }
	ReleaseKObj( (sKObj*)h );
	return TRUE;
}

DWORD GetCurrentDirectoryA( DWORD size, LPSTR buf )
{
	char tmp[PATH_MAX];
	if ( !getcwd( tmp, sizeof( tmp ) ) ) { SetLastErrorFromErrno(); return 0; }
	DWORD len = (DWORD)strlen( tmp );
	if ( !buf || size <= len ) return len + 1;
	memcpy( buf, tmp, len + 1 );
	return len;
}

BOOL SetCurrentDirectoryA( LPCSTR path ) { if ( chdir( NormPath( path ).c_str() ) == 0 ) return TRUE; SetLastErrorFromErrno(); return FALSE; }

DWORD GetModuleFileNameA( HMODULE, LPSTR buf, DWORD size )
{
	if ( !buf || size == 0 ) return 0;
	ssize_t n = readlink( "/proc/self/exe", buf, size - 1 );
	if ( n < 0 ) { buf[0] = '\0'; SetLastErrorFromErrno(); return 0; }
	if ( (DWORD)n >= size - 1 ) { buf[size - 1] = '\0'; SetLastError( ERROR_INSUFFICIENT_BUFFER ); return size; }
	buf[n] = '\0';
	return (DWORD)n;
}

DWORD GetFullPathNameA( LPCSTR path, DWORD size, LPSTR buf, LPSTR* pFilePart )
{
	std::string p = NormPath( path );
	std::string full;
	if ( !p.empty() && p[0] == '/' ) full = p;
	else
	{
		char cwd[PATH_MAX];
		if ( !getcwd( cwd, sizeof( cwd ) ) ) return 0;
		full = std::string( cwd ) + "/" + p;
	}
	if ( !buf || size <= full.size() ) return (DWORD)full.size() + 1;
	memcpy( buf, full.c_str(), full.size() + 1 );
	if ( pFilePart )
	{
		char* s = strrchr( buf, '/' );
		*pFilePart = s ? s + 1 : buf;
	}
	return (DWORD)full.size();
}

//=============================================================================
// INI files
//=============================================================================
namespace
{
	struct sIniFile
	{
		// section (lower-case) -> ordered list of (key, value)
		std::vector< std::pair< std::string, std::vector< std::pair< std::string, std::string > > > > sections;
	};

	std::string Trim( const std::string& s )
	{
		size_t b = s.find_first_not_of( " \t\r\n" );
		if ( b == std::string::npos ) return std::string();
		size_t e = s.find_last_not_of( " \t\r\n" );
		return s.substr( b, e - b + 1 );
	}

	bool IEquals( const std::string& a, const char* b )
	{
		return b && strcasecmp( a.c_str(), b ) == 0;
	}

	bool LoadIni( const char* file, sIniFile& ini )
	{
		std::ifstream in( NormPath( file ).c_str(), std::ios::binary );
		if ( !in ) return false;
		std::string line;
		bool first = true;
		while ( std::getline( in, line ) )
		{
			if ( first && line.size() >= 3 && (unsigned char)line[0] == 0xEF && (unsigned char)line[1] == 0xBB && (unsigned char)line[2] == 0xBF )
				line = line.substr( 3 );
			first = false;
			std::string t = Trim( line );
			if ( t.empty() || t[0] == ';' || t[0] == '#' ) continue;
			if ( t[0] == '[' )
			{
				size_t close = t.find( ']' );
				ini.sections.push_back( std::make_pair( Trim( t.substr( 1, close == std::string::npos ? std::string::npos : close - 1 ) ),
					std::vector< std::pair< std::string, std::string > >() ) );
				continue;
			}
			size_t eq = t.find( '=' );
			if ( eq == std::string::npos || ini.sections.empty() ) continue;
			std::string val = Trim( t.substr( eq + 1 ) );
			// Win32 strips one pair of surrounding quotes
			if ( val.size() >= 2 && ( ( val[0] == '"' && val[val.size() - 1] == '"' ) || ( val[0] == '\'' && val[val.size() - 1] == '\'' ) ) )
				val = val.substr( 1, val.size() - 2 );
			ini.sections.back().second.push_back( std::make_pair( Trim( t.substr( 0, eq ) ), val ) );
		}
		return true;
	}

	DWORD CopyOut( const std::string& s, LPSTR out, DWORD size )
	{
		if ( !out || size == 0 ) return 0;
		DWORD n = (DWORD)s.size();
		if ( n >= size ) n = size - 1;
		memcpy( out, s.data(), n );
		out[n] = '\0';
		return n;
	}

	// Copies a list of NUL-terminated strings ending with a double NUL.
	DWORD CopyOutList( const std::vector< std::string >& items, LPSTR out, DWORD size )
	{
		if ( !out || size < 2 ) { if ( out && size ) out[0] = '\0'; return 0; }
		DWORD pos = 0;
		for ( size_t i = 0; i < items.size(); ++i )
		{
			const std::string& s = items[i];
			if ( pos + s.size() + 2 > size ) { out[pos] = '\0'; out[pos + 1 < size ? pos + 1 : pos] = '\0'; return size - 2; }
			memcpy( out + pos, s.c_str(), s.size() + 1 );
			pos += (DWORD)s.size() + 1;
		}
		out[pos] = '\0';
		return pos;
	}
}

DWORD GetPrivateProfileStringA( LPCSTR section, LPCSTR key, LPCSTR def, LPSTR out, DWORD size, LPCSTR file )
{
	sIniFile ini;
	bool loaded = LoadIni( file, ini );
	if ( !section )
	{
		std::vector< std::string > names;
		for ( size_t i = 0; i < ini.sections.size(); ++i ) names.push_back( ini.sections[i].first );
		return CopyOutList( names, out, size );
	}
	if ( loaded )
	{
		for ( size_t i = 0; i < ini.sections.size(); ++i )
		{
			if ( !IEquals( ini.sections[i].first, section ) ) continue;
			if ( !key )
			{
				std::vector< std::string > keys;
				for ( size_t k = 0; k < ini.sections[i].second.size(); ++k ) keys.push_back( ini.sections[i].second[k].first );
				return CopyOutList( keys, out, size );
			}
			for ( size_t k = 0; k < ini.sections[i].second.size(); ++k )
				if ( IEquals( ini.sections[i].second[k].first, key ) )
					return CopyOut( ini.sections[i].second[k].second, out, size );
		}
	}
	if ( !key ) return CopyOutList( std::vector< std::string >(), out, size );
	return CopyOut( Trim( def ? def : "" ), out, size );
}

UINT GetPrivateProfileIntA( LPCSTR section, LPCSTR key, INT def, LPCSTR file )
{
	char buf[64];
	if ( GetPrivateProfileStringA( section, key, "", buf, sizeof( buf ), file ) == 0 ) return (UINT)def;
	// Win32 parses a leading decimal number (or 0x hex) and ignores the rest
	char* end = NULL;
	long v = ( buf[0] == '0' && ( buf[1] == 'x' || buf[1] == 'X' ) ) ? strtol( buf, &end, 16 ) : strtol( buf, &end, 10 );
	if ( end == buf ) return 0;
	return (UINT)v;
}

DWORD GetPrivateProfileSectionA( LPCSTR section, LPSTR out, DWORD size, LPCSTR file )
{
	sIniFile ini;
	std::vector< std::string > lines;
	if ( LoadIni( file, ini ) )
		for ( size_t i = 0; i < ini.sections.size(); ++i )
			if ( IEquals( ini.sections[i].first, section ) )
				for ( size_t k = 0; k < ini.sections[i].second.size(); ++k )
					lines.push_back( ini.sections[i].second[k].first + "=" + ini.sections[i].second[k].second );
	return CopyOutList( lines, out, size );
}

BOOL WritePrivateProfileStringA( LPCSTR section, LPCSTR key, LPCSTR value, LPCSTR file )
{
	if ( !section || !file ) return FALSE;
	std::string path = NormPath( file );
	std::vector< std::string > lines;
	{
		std::ifstream in( path.c_str(), std::ios::binary );
		std::string l;
		while ( std::getline( in, l ) ) { if ( !l.empty() && l[l.size() - 1] == '\r' ) l.erase( l.size() - 1 ); lines.push_back( l ); }
	}
	int secStart = -1, secEnd = (int)lines.size();
	for ( int i = 0; i < (int)lines.size(); ++i )
	{
		std::string t = Trim( lines[i] );
		if ( t.empty() || t[0] != '[' ) continue;
		if ( secStart >= 0 ) { secEnd = i; break; }
		size_t close = t.find( ']' );
		if ( IEquals( Trim( t.substr( 1, close == std::string::npos ? std::string::npos : close - 1 ) ), section ) ) secStart = i;
	}
	if ( secStart < 0 )
	{
		if ( !key ) return TRUE;
		lines.push_back( std::string( "[" ) + section + "]" );
		secStart = (int)lines.size() - 1;
		secEnd = (int)lines.size();
	}
	if ( !key )
		lines.erase( lines.begin() + secStart, lines.begin() + secEnd );	// delete the section
	else
	{
		int found = -1;
		for ( int i = secStart + 1; i < secEnd; ++i )
		{
			size_t eq = lines[i].find( '=' );
			if ( eq != std::string::npos && IEquals( Trim( lines[i].substr( 0, eq ) ), key ) ) { found = i; break; }
		}
		if ( !value ) { if ( found >= 0 ) lines.erase( lines.begin() + found ); }
		else if ( found >= 0 ) lines[found] = std::string( key ) + "=" + value;
		else
		{
			int at = secEnd;
			while ( at > secStart + 1 && Trim( lines[at - 1] ).empty() ) --at;	// before trailing blank lines
			lines.insert( lines.begin() + at, std::string( key ) + "=" + value );
		}
	}
	std::ofstream outf( path.c_str(), std::ios::binary | std::ios::trunc );
	if ( !outf ) { SetLastError( ERROR_ACCESS_DENIED ); return FALSE; }
	for ( size_t i = 0; i < lines.size(); ++i ) outf << lines[i] << "\r\n";
	return outf.good() ? TRUE : FALSE;
}

//=============================================================================
// System / process / debug output
//=============================================================================
void GetSystemInfo( LPSYSTEM_INFO info )
{
	if ( !info ) return;
	memset( info, 0, sizeof( *info ) );
	long n = sysconf( _SC_NPROCESSORS_ONLN );
	long page = sysconf( _SC_PAGESIZE );
	info->dwNumberOfProcessors = n > 0 ? (DWORD)n : 1;
	info->dwPageSize = page > 0 ? (DWORD)page : 4096;
	info->dwAllocationGranularity = 65536;
	info->wProcessorArchitecture = 9;	// PROCESSOR_ARCHITECTURE_AMD64
	info->dwActiveProcessorMask = info->dwNumberOfProcessors >= 64 ? ~(DWORD_PTR)0 : ( ( (DWORD_PTR)1 << info->dwNumberOfProcessors ) - 1 );
}

void GetNativeSystemInfo( LPSYSTEM_INFO info ) { GetSystemInfo( info ); }

BOOL GlobalMemoryStatusEx( LPMEMORYSTATUSEX status )
{
	struct sysinfo si;
	if ( !status || sysinfo( &si ) != 0 ) return FALSE;
	DWORD len = status->dwLength;
	memset( status, 0, sizeof( *status ) );
	status->dwLength = len;
	status->ullTotalPhys = (ULONGLONG)si.totalram * si.mem_unit;
	status->ullAvailPhys = (ULONGLONG)( si.freeram + si.bufferram ) * si.mem_unit;
	status->ullTotalPageFile = status->ullTotalPhys + (ULONGLONG)si.totalswap * si.mem_unit;
	status->ullAvailPageFile = status->ullAvailPhys + (ULONGLONG)si.freeswap * si.mem_unit;
	status->ullTotalVirtual = 0x7FFFFFFFFFFFULL;
	status->ullAvailVirtual = status->ullTotalVirtual;
	status->dwMemoryLoad = status->ullTotalPhys ? (DWORD)( 100 - status->ullAvailPhys * 100 / status->ullTotalPhys ) : 0;
	return TRUE;
}

void OutputDebugStringA( LPCSTR text )						{ if ( text ) fputs( text, stderr ); }
int MessageBoxA( HWND, LPCSTR text, LPCSTR caption, UINT )	{ fprintf( stderr, "[%s] %s\n", caption ? caption : "Message", text ? text : "" ); return 1; }
void ExitProcess( UINT uExitCode )							{ fflush( NULL ); _exit( (int)uExitCode ); }
BOOL SetConsoleTitleA( LPCSTR title )						{ if ( title && isatty( STDOUT_FILENO ) ) { printf( "\033]0;%s\007", title ); fflush( stdout ); } return TRUE; }

//=============================================================================
// Low-level file descriptors (io.h)
//=============================================================================
errno_t _sopen_s( int* pfh, const char* name, int oflag, int, int pmode )
{
	if ( !pfh ) return EINVAL;
	*pfh = -1;
	if ( !name ) return EINVAL;
	int fd = open( NormPath( name ).c_str(), oflag | O_CLOEXEC, pmode ? (mode_t)( pmode | S_IRGRP | S_IROTH ) : (mode_t)0644 );
	if ( fd < 0 ) return errno;
	*pfh = fd;
	return 0;
}

int _open( const char* name, int oflag, ... )
{
	mode_t mode = 0644;
	if ( oflag & O_CREAT )
	{
		va_list a;
		va_start( a, oflag );
		mode = (mode_t)va_arg( a, int );
		va_end( a );
	}
	return open( NormPath( name ).c_str(), oflag | O_CLOEXEC, mode );
}

long _filelength( int fd )
{
	struct stat st;
	return fstat( fd, &st ) == 0 ? (long)st.st_size : -1L;
}

//=============================================================================
// File mapping (CreateFileMappingA / MapViewOfFile / UnmapViewOfFile)
// Backed by mmap(MAP_SHARED) on the file, so several processes that map the
// same file share the memory, like a named Windows mapping on that file.
// The mapping name is ignored (only file-backed mappings are supported).
//=============================================================================
namespace
{
	struct sMapping : sKObj
	{
		sMapping( int f, unsigned long long s, bool w ) : sKObj( KOBJ_MAPPING ), fd( f ), size( s ), bWrite( w ) {}
		~sMapping() { if ( fd >= 0 ) close( fd ); }
		int					fd;
		unsigned long long	size;
		bool				bWrite;
	};

	std::mutex& ViewMutex() { static std::mutex* m = new std::mutex; return *m; }
	std::map<void*, size_t>& Views() { static std::map<void*, size_t>* v = new std::map<void*, size_t>; return *v; }
}

HANDLE CreateFileMappingA( HANDLE hFile, LPSECURITY_ATTRIBUTES, DWORD flProtect, DWORD dwMaxSizeHigh, DWORD dwMaxSizeLow, LPCSTR )
{
	sFile* f = AsFile( hFile );
	if ( !f ) return NULL;	// page-file backed mappings are not supported
	const bool bWrite = ( flProtect & ( PAGE_READWRITE | PAGE_EXECUTE_READWRITE ) ) != 0;
	unsigned long long size = ( (unsigned long long)dwMaxSizeHigh << 32 ) | dwMaxSizeLow;
	struct stat st;
	if ( fstat( f->fd, &st ) != 0 ) { SetLastErrorFromErrno(); return NULL; }
	if ( size == 0 )
		size = (unsigned long long)st.st_size;
	else if ( (unsigned long long)st.st_size < size )
	{
		if ( !bWrite || ftruncate( f->fd, (off_t)size ) != 0 ) { SetLastError( ERROR_ACCESS_DENIED ); return NULL; }	// Windows grows the file too
	}
	if ( size == 0 ) { SetLastError( ERROR_INVALID_PARAMETER ); return NULL; }
	int fd = dup( f->fd );
	if ( fd < 0 ) { SetLastErrorFromErrno(); return NULL; }
	return (HANDLE)new sMapping( fd, size, bWrite );
}

LPVOID MapViewOfFile( HANDLE hMap, DWORD dwAccess, DWORD dwOffsetHigh, DWORD dwOffsetLow, SIZE_T dwBytes )
{
	if ( !IsRealHandle( hMap ) || ( (sKObj*)hMap )->type != KOBJ_MAPPING ) { SetLastError( ERROR_INVALID_HANDLE ); return NULL; }
	sMapping* m = (sMapping*)hMap;
	unsigned long long off = ( (unsigned long long)dwOffsetHigh << 32 ) | dwOffsetLow;
	if ( off > m->size ) { SetLastError( ERROR_INVALID_PARAMETER ); return NULL; }
	size_t len = dwBytes ? (size_t)dwBytes : (size_t)( m->size - off );
	int prot = PROT_READ;
	if ( dwAccess & FILE_MAP_WRITE )
	{
		if ( !m->bWrite ) { SetLastError( ERROR_ACCESS_DENIED ); return NULL; }
		prot |= PROT_WRITE;
	}
	void* p = mmap( NULL, len, prot, MAP_SHARED, m->fd, (off_t)off );
	if ( p == MAP_FAILED ) { SetLastErrorFromErrno(); return NULL; }
	std::lock_guard<std::mutex> lock( ViewMutex() );
	Views()[p] = len;
	return p;
}

BOOL UnmapViewOfFile( LPCVOID p )
{
	size_t len;
	{
		std::lock_guard<std::mutex> lock( ViewMutex() );
		std::map<void*, size_t>::iterator it = Views().find( (void*)p );
		if ( it == Views().end() ) { SetLastError( ERROR_INVALID_ADDRESS ); return FALSE; }
		len = it->second;
		Views().erase( it );
	}
	return munmap( (void*)p, len ) == 0;
}

BOOL FlushViewOfFile( LPCVOID p, SIZE_T dwBytes )
{
	size_t len = dwBytes;
	if ( len == 0 )
	{
		std::lock_guard<std::mutex> lock( ViewMutex() );
		std::map<void*, size_t>::iterator it = Views().find( (void*)p );
		if ( it == Views().end() ) { SetLastError( ERROR_INVALID_ADDRESS ); return FALSE; }
		len = it->second;
	}
	return msync( (void*)p, len, MS_SYNC ) == 0;
}

//=============================================================================
// File times / attributes
//=============================================================================
static void TimespecToFileTime( const struct timespec& ts, LPFILETIME ft )
{
	U64ToFileTime( FILETIME_UNIX_EPOCH + (uint64_t)(int64_t)ts.tv_sec * 10000000ULL + (uint64_t)ts.tv_nsec / 100ULL, ft );
}

static struct timespec FileTimeToTimespec( const FILETIME* ft )
{
	uint64_t v = FileTimeToU64( ft );
	v = v > FILETIME_UNIX_EPOCH ? v - FILETIME_UNIX_EPOCH : 0;
	struct timespec ts;
	ts.tv_sec = (time_t)( v / 10000000ULL );
	ts.tv_nsec = (long)( ( v % 10000000ULL ) * 100ULL );
	return ts;
}

BOOL GetFileTime( HANDLE h, LPFILETIME pCreation, LPFILETIME pLastAccess, LPFILETIME pLastWrite )
{
	sFile* f = AsFile( h );
	if ( !f ) return FALSE;
	struct stat st;
	if ( fstat( f->fd, &st ) != 0 ) { SetLastErrorFromErrno(); return FALSE; }
	if ( pCreation ) TimespecToFileTime( st.st_ctim, pCreation );		// no birth time in struct stat
	if ( pLastAccess ) TimespecToFileTime( st.st_atim, pLastAccess );
	if ( pLastWrite ) TimespecToFileTime( st.st_mtim, pLastWrite );
	return TRUE;
}

BOOL SetFileTime( HANDLE h, const FILETIME* /*pCreation*/, const FILETIME* pLastAccess, const FILETIME* pLastWrite )
{
	sFile* f = AsFile( h );
	if ( !f ) return FALSE;
	struct timespec ts[2];
	ts[0].tv_sec = 0; ts[0].tv_nsec = UTIME_OMIT;
	ts[1].tv_sec = 0; ts[1].tv_nsec = UTIME_OMIT;
	if ( pLastAccess ) ts[0] = FileTimeToTimespec( pLastAccess );
	if ( pLastWrite ) ts[1] = FileTimeToTimespec( pLastWrite );
	if ( futimens( f->fd, ts ) != 0 ) { SetLastErrorFromErrno(); return FALSE; }
	return TRUE;
}

BOOL DosDateTimeToFileTime( WORD wFatDate, WORD wFatTime, LPFILETIME ft )
{
	if ( !ft ) return FALSE;
	SYSTEMTIME st;
	memset( &st, 0, sizeof( st ) );
	st.wYear = (WORD)( ( wFatDate >> 9 ) + 1980 );
	st.wMonth = (WORD)( ( wFatDate >> 5 ) & 0x0F );
	st.wDay = (WORD)( wFatDate & 0x1F );
	st.wHour = (WORD)( wFatTime >> 11 );
	st.wMinute = (WORD)( ( wFatTime >> 5 ) & 0x3F );
	st.wSecond = (WORD)( ( wFatTime & 0x1F ) * 2 );
	if ( st.wMonth < 1 || st.wMonth > 12 || st.wDay < 1 || st.wHour > 23 || st.wMinute > 59 || st.wSecond > 59 )
	{
		SetLastError( ERROR_INVALID_PARAMETER );
		return FALSE;
	}
	return SystemTimeToFileTime( &st, ft );
}

BOOL SetFileAttributesA( LPCSTR name, DWORD attributes )
{
	if ( !name ) { SetLastError( ERROR_INVALID_PARAMETER ); return FALSE; }
	std::string path = NormPath( name );
	struct stat st;
	if ( stat( path.c_str(), &st ) != 0 ) { SetLastErrorFromErrno(); return FALSE; }
	mode_t mode = st.st_mode & 07777;
	if ( attributes & FILE_ATTRIBUTE_READONLY )
		mode &= (mode_t)~( S_IWUSR | S_IWGRP | S_IWOTH );
	else
		mode |= S_IWUSR;
	if ( chmod( path.c_str(), mode ) != 0 ) { SetLastErrorFromErrno(); return FALSE; }
	return TRUE;		// other attributes (hidden, archive, ...) have no Linux equivalent
}

#endif // !_WIN32
