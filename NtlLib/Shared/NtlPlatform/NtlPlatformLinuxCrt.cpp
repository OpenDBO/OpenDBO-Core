// NtlPlatformLinuxCrt.cpp - Linux implementation of NtlPlatformLinuxCrt.h
#if !defined(_WIN32)

#include "NtlPlatform.h"

#include <errno.h>
#include <stdlib.h>
#include <string>
#include <sys/stat.h>
#include <sys/utsname.h>
#include <time.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/random.h>
#include <limits.h>

// ---- scanf_s ---------------------------------------------------------------
// MSVC's secure scanf takes a buffer size (unsigned) after every %s, %c, %[
// argument. glibc's scanf does not, so: walk the format, read every pointer
// argument into an array, drop the sizes, and add a width to the conversion so
// the buffer cannot overflow. All scanf arguments are pointers, and extra
// arguments to sscanf are ignored, so a fixed-size call works.
namespace
{
	const int kMaxConversions = 64;

	// Returns -2 on a format this shim does not support (then nothing is read).
	int BuildPlainScanf( const char* fmt, va_list args, std::string& outFmt, void** ptrs )
	{
		int count = 0;
		for ( const char* p = fmt; *p; ++p )
		{
			outFmt += *p;
			if ( *p != '%' )
				continue;
			++p;
			if ( *p == '%' ) { outFmt += '%'; continue; }
			bool suppress = false;
			if ( *p == '*' ) { suppress = true; outFmt += *p++; }
			int width = 0;
			const char* widthStart = p;
			while ( *p >= '0' && *p <= '9' ) width = width * 10 + ( *p++ - '0' );
			std::string widthText( widthStart, p );
			std::string length;
			while ( *p == 'h' || *p == 'l' || *p == 'L' || *p == 'j' || *p == 'z' || *p == 't' || *p == 'q' || *p == 'I' || ( *p >= '0' && *p <= '9' && !length.empty() && length[0] == 'I' ) )
				length += *p++;
			if ( length == "I64" ) length = "ll";
			else if ( length == "I32" ) length = "";
			else if ( length == "I" ) length = "z";
			if ( !*p ) return -2;
			char conv = *p;
			std::string set;
			if ( conv == '[' )
			{
				set += *p++;
				if ( *p == '^' ) set += *p++;
				if ( *p == ']' ) set += *p++;
				while ( *p && *p != ']' ) set += *p++;
				if ( !*p ) return -2;
				set += ']';
			}
			bool sized = ( conv == 's' || conv == 'c' || conv == '[' ) && length.empty();
			if ( ( conv == 's' || conv == 'c' || conv == '[' ) && !length.empty() )
				return -2;	// wide %ls / %lc: not used with the narrow functions
			if ( suppress )
			{
				outFmt += widthText + length + ( conv == '[' ? set : std::string( 1, conv ) );
				continue;
			}
			if ( count >= kMaxConversions ) return -2;
			void* target = va_arg( args, void* );
			ptrs[count++] = target;
			if ( sized )
			{
				unsigned size = va_arg( args, unsigned );
				if ( size == 0 ) return -2;
				if ( conv == 'c' )
				{
					int n = width ? width : 1;
					if ( (unsigned)n > size ) return -2;
				}
				else
				{
					unsigned maxChars = size - 1;
					if ( !width || (unsigned)width > maxChars ) width = (int)maxChars;
					widthText = std::to_string( width );
				}
			}
			outFmt += widthText + length + ( conv == '[' ? set : std::string( 1, conv ) );
		}
		return count;
	}

	template <typename Reader>
	int ScanWith( Reader read, const char* fmt, va_list args )
	{
		if ( !fmt ) { errno = EINVAL; return EOF; }
		std::string plain;
		void* p[kMaxConversions] = { 0 };
		if ( BuildPlainScanf( fmt, args, plain, p ) == -2 ) { errno = EINVAL; return EOF; }
		return read( plain.c_str(), p );
	}
}

#define NTL_SCAN_ARGS( p )	p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7], p[8], p[9], p[10], p[11], p[12], p[13], p[14], p[15], \
	p[16], p[17], p[18], p[19], p[20], p[21], p[22], p[23], p[24], p[25], p[26], p[27], p[28], p[29], p[30], p[31], \
	p[32], p[33], p[34], p[35], p[36], p[37], p[38], p[39], p[40], p[41], p[42], p[43], p[44], p[45], p[46], p[47], \
	p[48], p[49], p[50], p[51], p[52], p[53], p[54], p[55], p[56], p[57], p[58], p[59], p[60], p[61], p[62], p[63]

#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wformat-nonliteral"
#pragma GCC diagnostic ignored "-Wformat-extra-args"
#pragma GCC diagnostic ignored "-Wformat-security"

int vsscanf_s( const char* src, const char* fmt, va_list args )
{
	if ( !src ) { errno = EINVAL; return EOF; }
	return ScanWith( [src]( const char* f, void** p ) { return sscanf( src, f, NTL_SCAN_ARGS( p ) ); }, fmt, args );
}

int sscanf_s( const char* src, const char* fmt, ... )
{
	va_list args;
	va_start( args, fmt );
	int r = vsscanf_s( src, fmt, args );
	va_end( args );
	return r;
}

int fscanf_s( FILE* f, const char* fmt, ... )
{
	if ( !f ) { errno = EINVAL; return EOF; }
	va_list args;
	va_start( args, fmt );
	int r = ScanWith( [f]( const char* fm, void** p ) { return fscanf( f, fm, NTL_SCAN_ARGS( p ) ); }, fmt, args );
	va_end( args );
	return r;
}

#pragma GCC diagnostic pop

int vsnprintf_s( char* dst, size_t size, size_t count, const char* fmt, va_list args )
{
	return _vsnprintf_s( dst, size, count, fmt, args );
}

// ---- Paths -----------------------------------------------------------------
namespace
{
	errno_t CopyPart( char* dst, size_t size, const char* begin, const char* end )
	{
		if ( !dst ) return 0;
		size_t n = (size_t)( end - begin );
		if ( size && n >= size ) { dst[0] = 0; return ERANGE; }
		memcpy( dst, begin, n );
		dst[n] = 0;
		return 0;
	}
}

errno_t _splitpath_s( const char* path, char* drive, size_t driveSize, char* dir, size_t dirSize, char* fname, size_t fnameSize, char* ext, size_t extSize )
{
	if ( !path ) return EINVAL;
	const char* p = path;
	const char* driveEnd = p;
	if ( p[0] && p[1] == ':' && ( ( p[0] >= 'A' && p[0] <= 'Z' ) || ( p[0] >= 'a' && p[0] <= 'z' ) ) )
		driveEnd = p + 2;	// keep Windows-style paths from config files working
	const char* lastSep = NULL;
	for ( const char* q = driveEnd; *q; ++q )
		if ( *q == '/' || *q == '\\' ) lastSep = q;
	const char* nameStart = lastSep ? lastSep + 1 : driveEnd;
	const char* end = path + strlen( path );
	const char* dot = NULL;
	for ( const char* q = nameStart; q < end; ++q )
		if ( *q == '.' ) dot = q;
	if ( !dot ) dot = end;
	errno_t e = 0;
	if ( CopyPart( drive, driveSize, path, driveEnd ) ) e = ERANGE;
	if ( CopyPart( dir, dirSize, driveEnd, nameStart ) ) e = ERANGE;
	if ( CopyPart( fname, fnameSize, nameStart, dot ) ) e = ERANGE;
	if ( CopyPart( ext, extSize, dot, end ) ) e = ERANGE;
	return e;
}

void _splitpath( const char* path, char* drive, char* dir, char* fname, char* ext )
{
	_splitpath_s( path, drive, drive ? _MAX_DRIVE : 0, dir, dir ? _MAX_DIR : 0, fname, fname ? _MAX_FNAME : 0, ext, ext ? _MAX_EXT : 0 );
}

errno_t _makepath_s( char* path, size_t size, const char* drive, const char* dir, const char* fname, const char* ext )
{
	if ( !path || !size ) return EINVAL;
	std::string out;
	if ( drive && *drive ) { out += drive[0]; out += ':'; }
	if ( dir && *dir )
	{
		out += dir;
		char last = out.back();
		if ( last != '/' && last != '\\' ) out += '/';
	}
	if ( fname ) out += fname;
	if ( ext && *ext )
	{
		if ( *ext != '.' ) out += '.';
		out += ext;
	}
	if ( out.size() >= size ) { path[0] = 0; return ERANGE; }
	memcpy( path, out.c_str(), out.size() + 1 );
	return 0;
}

void _makepath( char* path, const char* drive, const char* dir, const char* fname, const char* ext )
{
	_makepath_s( path, _MAX_PATH, drive, dir, fname, ext );
}

// ---- Files -----------------------------------------------------------------
namespace
{
	void ToFileTime( const struct timespec& ts, FILETIME& ft )
	{
		// 100 ns ticks since 1601-01-01
		unsigned long long t = ( (unsigned long long)ts.tv_sec + 11644473600ULL ) * 10000000ULL + (unsigned long long)ts.tv_nsec / 100ULL;
		ft.dwLowDateTime = (DWORD)( t & 0xFFFFFFFFULL );
		ft.dwHighDateTime = (DWORD)( t >> 32 );
	}
}

BOOL GetFileAttributesExA( LPCSTR path, GET_FILEEX_INFO_LEVELS level, LPVOID info )
{
	if ( !path || !info || level != GetFileExInfoStandard ) { errno = EINVAL; return FALSE; }
	DWORD attrs = GetFileAttributesA( path );	// shared path normalization and case-insensitive lookup
	if ( attrs == INVALID_FILE_ATTRIBUTES ) return FALSE;
	std::string real = path;
	for ( char& c : real ) if ( c == '\\' ) c = '/';
	struct stat st;
	if ( lstat( real.c_str(), &st ) != 0 && stat( real.c_str(), &st ) != 0 )
	{
		memset( info, 0, sizeof( WIN32_FILE_ATTRIBUTE_DATA ) );
		( (WIN32_FILE_ATTRIBUTE_DATA*)info )->dwFileAttributes = attrs;
		return TRUE;	// found only case-insensitively: attributes are right, times unknown
	}
	WIN32_FILE_ATTRIBUTE_DATA* d = (WIN32_FILE_ATTRIBUTE_DATA*)info;
	d->dwFileAttributes = attrs | ( S_ISLNK( st.st_mode ) ? FILE_ATTRIBUTE_REPARSE_POINT : 0 );
	ToFileTime( st.st_ctim, d->ftCreationTime );
	ToFileTime( st.st_atim, d->ftLastAccessTime );
	ToFileTime( st.st_mtim, d->ftLastWriteTime );
	unsigned long long size = S_ISDIR( st.st_mode ) ? 0 : (unsigned long long)st.st_size;
	d->nFileSizeHigh = (DWORD)( size >> 32 );
	d->nFileSizeLow = (DWORD)( size & 0xFFFFFFFFULL );
	return TRUE;
}

HANDLE CreateFileW( LPCWSTR name, DWORD access, DWORD share, LPSECURITY_ATTRIBUTES sa, DWORD disposition, DWORD flags, HANDLE hTemplate )
{
	if ( !name ) { errno = EINVAL; return INVALID_HANDLE_VALUE; }
	return CreateFileA( NtlUtf16ToUtf8( name ).c_str(), access, share, sa, disposition, flags, hTemplate );
}

// ---- Code pages ------------------------------------------------------------
namespace
{
	bool IsDbcs( UINT cp ) { return cp == 932 || cp == 936 || cp == 949 || cp == 950; }
}

BOOL GetCPInfo( UINT codePage, LPCPINFO info )
{
	if ( !info ) return FALSE;
	if ( codePage == CP_ACP ) codePage = GetACP();
	memset( info, 0, sizeof( *info ) );
	info->DefaultChar[0] = '?';
	if ( codePage == CP_UTF8 ) { info->MaxCharSize = 4; return TRUE; }
	if ( !IsDbcs( codePage ) ) { info->MaxCharSize = 1; return TRUE; }
	info->MaxCharSize = 2;
	// Lead byte ranges, as Windows reports them (pairs, zero-terminated)
	const BYTE* ranges = NULL;
	static const BYTE cp932[] = { 0x81, 0x9F, 0xE0, 0xFC, 0, 0 };
	static const BYTE cp936[] = { 0x81, 0xFE, 0, 0 };
	static const BYTE cp949[] = { 0x81, 0xFE, 0, 0 };
	static const BYTE cp950[] = { 0x81, 0xFE, 0, 0 };
	switch ( codePage )
	{
	case 932: ranges = cp932; break;
	case 936: ranges = cp936; break;
	case 949: ranges = cp949; break;
	default:  ranges = cp950; break;
	}
	for ( int i = 0; i < MAX_LEADBYTES && ranges[i]; ++i ) info->LeadByte[i] = ranges[i];
	return TRUE;
}

BOOL IsDBCSLeadByteEx( UINT codePage, BYTE ch )
{
	CPINFO info;
	if ( !GetCPInfo( codePage, &info ) ) return FALSE;
	for ( int i = 0; i + 1 < MAX_LEADBYTES && info.LeadByte[i]; i += 2 )
		if ( ch >= info.LeadByte[i] && ch <= info.LeadByte[i + 1] ) return TRUE;
	return FALSE;
}

// ---- Errors ----------------------------------------------------------------
DWORD FormatMessageA( DWORD flags, LPCVOID source, DWORD messageId, DWORD, LPSTR buffer, DWORD size, va_list* )
{
	std::string text;
	if ( flags & FORMAT_MESSAGE_FROM_STRING )
		text = source ? (const char*)source : "";
	else
	{
		char tmp[256];
		const char* msg = strerror_r( (int)messageId, tmp, sizeof( tmp ) );	// GNU variant returns the string
		text = msg ? msg : "unknown error";
		text += "\r\n";
	}
	if ( !buffer ) return 0;
	if ( flags & FORMAT_MESSAGE_ALLOCATE_BUFFER )
	{
		char* mem = (char*)malloc( text.size() + 1 );
		if ( !mem ) return 0;
		memcpy( mem, text.c_str(), text.size() + 1 );
		*(char**)buffer = mem;
		return (DWORD)text.size();
	}
	if ( !size ) return 0;
	size_t n = text.size() < size - 1 ? text.size() : size - 1;
	memcpy( buffer, text.c_str(), n );
	buffer[n] = 0;
	return (DWORD)n;
}

HLOCAL LocalFree( HLOCAL mem )
{
	free( mem );
	return NULL;
}

// ---- System info -----------------------------------------------------------
BOOL GetVersionExA( LPOSVERSIONINFOA info )
{
	if ( !info ) return FALSE;
	DWORD cb = info->dwOSVersionInfoSize;
	memset( info, 0, sizeof( *info ) );
	info->dwOSVersionInfoSize = cb;
	info->dwPlatformId = VER_PLATFORM_WIN32_NT;
	struct utsname u;
	if ( uname( &u ) == 0 )
	{
		unsigned a = 0, b = 0, c = 0;
		sscanf( u.release, "%u.%u.%u", &a, &b, &c );
		info->dwMajorVersion = a;
		info->dwMinorVersion = b;
		info->dwBuildNumber = c;
		snprintf( info->szCSDVersion, sizeof( info->szCSDVersion ), "%s %s", u.sysname, u.release );
	}
	return TRUE;
}

namespace
{
	unsigned long long StatusKb( const char* key )	// /proc/self/status "VmRSS:   1234 kB"
	{
		FILE* f = fopen( "/proc/self/status", "r" );
		if ( !f ) return 0;
		char line[256];
		unsigned long long v = 0;
		size_t keyLen = strlen( key );
		while ( fgets( line, sizeof( line ), f ) )
		{
			if ( strncmp( line, key, keyLen ) == 0 && line[keyLen] == ':' )
			{
				v = strtoull( line + keyLen + 1, NULL, 10 );
				break;
			}
		}
		fclose( f );
		return v * 1024ULL;
	}
}

BOOL GetProcessMemoryInfo( HANDLE, PPROCESS_MEMORY_COUNTERS c, DWORD cb )
{
	if ( !c || cb < sizeof( PROCESS_MEMORY_COUNTERS ) ) return FALSE;
	memset( c, 0, cb );
	c->cb = cb;
	c->WorkingSetSize = (SIZE_T)StatusKb( "VmRSS" );
	c->PeakWorkingSetSize = (SIZE_T)StatusKb( "VmHWM" );
	c->PagefileUsage = (SIZE_T)StatusKb( "VmSize" );
	c->PeakPagefileUsage = (SIZE_T)StatusKb( "VmPeak" );
	if ( cb >= sizeof( PROCESS_MEMORY_COUNTERS_EX ) )
		( (PROCESS_MEMORY_COUNTERS_EX*)c )->PrivateUsage = (SIZE_T)StatusKb( "RssAnon" );
	FILE* f = fopen( "/proc/self/stat", "r" );
	if ( f )
	{
		// fields: pid (comm) state ppid ... minflt(10) cminflt majflt(12)
		char buf[1024];
		if ( fgets( buf, sizeof( buf ), f ) )
		{
			const char* p = strrchr( buf, ')' );
			unsigned long long minflt = 0, majflt = 0;
			if ( p && sscanf( p + 2, "%*c %*d %*d %*d %*d %*d %*u %llu %*u %llu", &minflt, &majflt ) == 2 )
				c->PageFaultCount = (DWORD)( minflt + majflt );
		}
		fclose( f );
	}
	return TRUE;
}

BOOL GetProcessIoCounters( HANDLE, PIO_COUNTERS c )
{
	if ( !c ) return FALSE;
	memset( c, 0, sizeof( *c ) );
	FILE* f = fopen( "/proc/self/io", "r" );
	if ( !f ) return TRUE;	// not readable in some containers: report zeros
	char key[64];
	unsigned long long v;
	while ( fscanf( f, "%63[^:]: %llu\n", key, &v ) == 2 )
	{
		if ( !strcmp( key, "syscr" ) ) c->ReadOperationCount = v;
		else if ( !strcmp( key, "syscw" ) ) c->WriteOperationCount = v;
		else if ( !strcmp( key, "rchar" ) ) c->ReadTransferCount = v;
		else if ( !strcmp( key, "wchar" ) ) c->WriteTransferCount = v;
	}
	fclose( f );
	return TRUE;
}

BOOL QueryThreadCycleTime( HANDLE, PULONG64 cycles )
{
	// Only the calling thread is supported (that is how the server uses it).
	if ( !cycles ) return FALSE;
	struct timespec ts;
	if ( clock_gettime( CLOCK_THREAD_CPUTIME_ID, &ts ) != 0 ) return FALSE;
	*cycles = (ULONG64)ts.tv_sec * 1000000000ULL + (ULONG64)ts.tv_nsec;
	return TRUE;
}

DWORD GetTimeZoneInformation( LPTIME_ZONE_INFORMATION tz )
{
	if ( !tz ) return TIME_ZONE_ID_INVALID;
	memset( tz, 0, sizeof( *tz ) );
	time_t now = time( NULL );
	struct tm local;
	localtime_r( &now, &local );
	tz->Bias = (LONG)( -local.tm_gmtoff / 60 );
	std::u16string std16 = NtlUtf8ToUtf16( tzname[0] ? tzname[0] : "UTC" );
	std::u16string dst16 = NtlUtf8ToUtf16( tzname[1] ? tzname[1] : "" );
	for ( size_t i = 0; i < 31 && i < std16.size(); ++i ) tz->StandardName[i] = std16[i];
	for ( size_t i = 0; i < 31 && i < dst16.size(); ++i ) tz->DaylightName[i] = dst16[i];
	if ( local.tm_isdst > 0 )
	{
		// tm_gmtoff already includes DST; Windows reports Bias without it and DaylightBias = -60
		tz->Bias += 60;
		tz->DaylightBias = -60;
		return TIME_ZONE_ID_DAYLIGHT;
	}
	return daylight ? TIME_ZONE_ID_STANDARD : TIME_ZONE_ID_UNKNOWN;
}

BOOL TerminateProcess( HANDLE hProcess, UINT uExitCode )
{
	if ( hProcess != GetCurrentProcess() )
	{
		SetLastError( ERROR_ACCESS_DENIED );	// other processes: not supported
		return FALSE;
	}
	_exit( (int)uExitCode );
}

DWORD GetEnvironmentVariableA( LPCSTR name, LPSTR buf, DWORD size )
{
	const char* v = name ? getenv( name ) : NULL;
	if ( !v ) { SetLastError( ERROR_ENVVAR_NOT_FOUND ); return 0; }
	size_t len = strlen( v );
	if ( !buf || size <= len ) return (DWORD)( len + 1 );	// required size, terminator included
	memcpy( buf, v, len + 1 );
	return (DWORD)len;
}

HRESULT CoCreateGuid( GUID* pGuid )
{
	if ( !pGuid ) return E_INVALIDARG;
	unsigned char b[16];
	size_t got = 0;
	while ( got < sizeof( b ) )
	{
		ssize_t n = getrandom( b + got, sizeof( b ) - got, 0 );
		if ( n < 0 ) { if ( errno == EINTR ) continue; return E_FAIL; }
		got += (size_t)n;
	}
	memcpy( pGuid, b, sizeof( b ) );
	pGuid->Data3 = (WORD)( ( pGuid->Data3 & 0x0FFF ) | 0x4000 );	// version 4 (in the field, like UuidCreate)
	pGuid->Data4[0] = (BYTE)( ( pGuid->Data4[0] & 0x3F ) | 0x80 );	// RFC 4122 variant
	return S_OK;
}

BOOL EnumProcessModules( HANDLE hProcess, HMODULE* phModules, DWORD cb, LPDWORD pcbNeeded )
{
	if ( hProcess != GetCurrentProcess() && hProcess != NULL ) { SetLastError( ERROR_ACCESS_DENIED ); return FALSE; }
	if ( pcbNeeded ) *pcbNeeded = sizeof( HMODULE );
	if ( phModules && cb >= sizeof( HMODULE ) ) phModules[0] = (HMODULE)1;	// the main executable
	return TRUE;
}

DWORD GetModuleBaseNameA( HANDLE hProcess, HMODULE hModule, LPSTR buf, DWORD size )
{
	if ( !buf || size == 0 ) { SetLastError( ERROR_INVALID_PARAMETER ); return 0; }
	if ( hProcess != GetCurrentProcess() && hProcess != NULL ) { SetLastError( ERROR_ACCESS_DENIED ); return 0; }
	char path[PATH_MAX];
	ssize_t n = readlink( "/proc/self/exe", path, sizeof( path ) - 1 );
	if ( n <= 0 ) { SetLastError( ERROR_FILE_NOT_FOUND ); return 0; }
	path[n] = 0;
	const char* base = strrchr( path, '/' );
	base = base ? base + 1 : path;
	size_t len = strlen( base );
	if ( len >= size ) len = size - 1;	// truncated like Windows
	memcpy( buf, base, len );
	buf[len] = 0;
	return (DWORD)len;
}

int _vscprintf( const char* fmt, va_list args )
{
	if ( !fmt ) return -1;
	va_list copy;
	va_copy( copy, args );
	int n = vsnprintf( NULL, 0, fmt, copy );
	va_end( copy );
	return n;
}

#endif // !_WIN32
