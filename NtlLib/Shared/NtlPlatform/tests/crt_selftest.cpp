// Self-test for NtlPlatformLinuxCrt (scanf_s, paths, file attributes, system info).
//   clang++ -std=c++17 -Wall -pthread -fms-extensions -mms-bitfields -I.. -I../linux_shim crt_selftest.cpp ../NtlPlatformLinux.cpp ../NtlWideLinux.cpp ../NtlPlatformLinuxCrt.cpp -o /tmp/crt_selftest && /tmp/crt_selftest
#include <windows.h>
#include <string>

static int g_failures = 0;
#define CHECK( cond ) do { if ( !( cond ) ) { ++g_failures; fprintf( stderr, "FAIL %s:%d  %s\n", __FILE__, __LINE__, #cond ); } } while ( 0 )

int main()
{
	// scanf_s: MSVC argument lists (buffer sizes after %s/%c/%[) must work and never overflow
	char name[8] = { 0 };
	int level = 0;
	unsigned int id = 0;
	CHECK( sscanf_s( "Goku 70 1234", "%s %d %u", name, (unsigned)sizeof( name ), &level, &id ) == 3 );
	CHECK( strcmp( name, "Goku" ) == 0 && level == 70 && id == 1234 );
	char small[4] = { 'x', 'x', 'x', 'x' };
	CHECK( sscanf_s( "Vegeta", "%s", small, (unsigned)sizeof( small ) ) == 1 && strcmp( small, "Veg" ) == 0 );
	char c2[2];
	CHECK( sscanf_s( "ab", "%2c", c2, (unsigned)sizeof( c2 ) ) == 1 && c2[0] == 'a' && c2[1] == 'b' );
	char set[16];
	CHECK( sscanf_s( "key=value", "%[^=]=%s", set, (unsigned)sizeof( set ), name, (unsigned)sizeof( name ) ) == 2 && strcmp( set, "key" ) == 0 && strcmp( name, "value" ) == 0 );
	long long big = 0;
	CHECK( sscanf_s( "9000000000", "%I64d", &big ) == 1 && big == 9000000000LL );
	int skipped = 0;
	CHECK( sscanf_s( "1 2", "%*d %d", &skipped ) == 1 && skipped == 2 );
	CHECK( sscanf_s( "100%", "%d%%", &level ) == 1 && level == 100 );

	// paths
	char drive[_MAX_DRIVE], dir[_MAX_DIR], fname[_MAX_FNAME], ext[_MAX_EXT];
	_splitpath( "data/tables/item.rdf", drive, dir, fname, ext );
	CHECK( !strcmp( drive, "" ) && !strcmp( dir, "data/tables/" ) && !strcmp( fname, "item" ) && !strcmp( ext, ".rdf" ) );
	_splitpath( "C:\\DBO\\pack\\tbl.pak", drive, dir, fname, ext );
	CHECK( !strcmp( drive, "C:" ) && !strcmp( dir, "\\DBO\\pack\\" ) && !strcmp( fname, "tbl" ) && !strcmp( ext, ".pak" ) );
	_splitpath( "noext", drive, dir, fname, ext );
	CHECK( !strcmp( dir, "" ) && !strcmp( fname, "noext" ) && !strcmp( ext, "" ) );
	char path[_MAX_PATH];
	_makepath( path, NULL, "logs", "game", "txt" );
	CHECK( !strcmp( path, "logs/game.txt" ) );
	CHECK( _makepath_s( path, 6, NULL, "logs", "game", ".txt" ) == ERANGE && path[0] == 0 );

	// CRT bits
	CHECK( _memicmp( "HeLLo", "hello", 5 ) == 0 && _memicmp( "abc", "abd", 3 ) < 0 );
	CHECK( lstrlen( "abc" ) == 3 && lstrcmpi( "ABC", "abc" ) == 0 );
	int x = 0;
	CHECK( PtrToUlong( (void*)(ULONG_PTR)0x1234 ) == 0x1234u && !IsBadReadPtr( &x, sizeof( x ) ) && IsBadReadPtr( NULL, 4 ) );

	// files
	FILE* f = fopen( "/tmp/ntl_crt_selftest.bin", "wb" );
	CHECK( f != NULL );
	if ( f ) { fwrite( "12345", 1, 5, f ); fclose( f ); }
	WIN32_FILE_ATTRIBUTE_DATA fa;
	CHECK( GetFileAttributesEx( "/tmp/ntl_crt_selftest.bin", GetFileExInfoStandard, &fa ) && fa.nFileSizeLow == 5 && !( fa.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) );
	CHECK( GetFileAttributesEx( "/tmp", GetFileExInfoStandard, &fa ) && ( fa.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY ) );
	CHECK( !GetFileAttributesEx( "/tmp/does/not/exist", GetFileExInfoStandard, &fa ) );
	remove( "/tmp/ntl_crt_selftest.bin" );

	// code pages
	CPINFO cp;
	CHECK( GetCPInfo( 949, &cp ) && cp.MaxCharSize == 2 && IsDBCSLeadByteEx( 949, 0xB0 ) && !IsDBCSLeadByteEx( 949, 'A' ) );
	CHECK( GetCPInfo( 1252, &cp ) && cp.MaxCharSize == 1 );

	// errors / system info
	char* msg = NULL;
	CHECK( FormatMessage( FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_ALLOCATE_BUFFER, NULL, ENOENT, 0, (LPSTR)&msg, 0, NULL ) > 0 && msg != NULL );
	LocalFree( msg );
	OSVERSIONINFO ver = { sizeof( ver ) };
	CHECK( GetVersionEx( &ver ) && ver.dwPlatformId == VER_PLATFORM_WIN32_NT && ver.dwMajorVersion > 0 );
	PROCESS_MEMORY_COUNTERS pmc;
	CHECK( GetProcessMemoryInfo( NULL, &pmc, sizeof( pmc ) ) && pmc.WorkingSetSize > 0 && pmc.PeakWorkingSetSize >= pmc.WorkingSetSize );
	IO_COUNTERS io;
	CHECK( GetProcessIoCounters( NULL, &io ) );
	ULONG64 c1 = 0, c2v = 0;
	CHECK( QueryThreadCycleTime( NULL, &c1 ) );
	volatile unsigned long long spin = 0;
	for ( int i = 0; i < 2000000; ++i ) spin += i;
	CHECK( QueryThreadCycleTime( NULL, &c2v ) && c2v > c1 );
	TIME_ZONE_INFORMATION tz;
	CHECK( GetTimeZoneInformation( &tz ) != TIME_ZONE_ID_INVALID );

	// process helpers
	CHECK( _flushall() == 0 );
	CHECK( !TerminateProcess( (HANDLE)(intptr_t)1234, 0 ) );
	C_ASSERT( sizeof( DWORD ) == 4 );

	// environment
	setenv( "NTL_SELFTEST_ENV", "hello", 1 );
	char env[8];
	CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV", env, sizeof( env ) ) == 5 && !strcmp( env, "hello" ) );
	CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV", env, 3 ) == 6 );
	CHECK( GetEnvironmentVariableA( "NTL_SELFTEST_ENV_MISSING", env, sizeof( env ) ) == 0 );

	// GUID
	GUID g1, g2;
	CHECK( CoCreateGuid( &g1 ) == S_OK && CoCreateGuid( &g2 ) == S_OK && memcmp( &g1, &g2, sizeof( GUID ) ) != 0 && ( g1.Data3 >> 12 ) == 4 );
	C_ASSERT( sizeof( GUID ) == 16 );

	// file mapping shared between two mappings of the same file (like two channels)
	{
		remove( "/tmp/ntl_map_selftest.bin" );
		HANDLE f1 = CreateFileA( "/tmp/ntl_map_selftest.bin", GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL );
		HANDLE f2 = CreateFileA( "/tmp/ntl_map_selftest.bin", GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL );
		CHECK( f1 != INVALID_HANDLE_VALUE && f2 != INVALID_HANDLE_VALUE );
		HANDLE m1 = CreateFileMappingA( f1, NULL, PAGE_READWRITE, 0, 64, "A" );
		HANDLE m2 = CreateFileMappingA( f2, NULL, PAGE_READWRITE, 0, 64, "A" );
		CHECK( m1 != NULL && m2 != NULL );
		volatile LONG* p1 = (volatile LONG*)MapViewOfFile( m1, FILE_MAP_ALL_ACCESS, 0, 0, 64 );
		volatile LONG* p2 = (volatile LONG*)MapViewOfFile( m2, FILE_MAP_ALL_ACCESS, 0, 0, 64 );
		CHECK( p1 != NULL && p2 != NULL && p1[0] == 0 );
		if ( p1 && p2 ) { InterlockedIncrement( (LONG*)&p1[0] ); InterlockedIncrement( (LONG*)&p2[0] ); CHECK( p1[0] == 2 && p2[0] == 2 ); }
		CHECK( UnmapViewOfFile( (LPCVOID)p1 ) && UnmapViewOfFile( (LPCVOID)p2 ) && !UnmapViewOfFile( (LPCVOID)p2 ) );
		CHECK( CloseHandle( m1 ) && CloseHandle( m2 ) && CloseHandle( f1 ) && CloseHandle( f2 ) );
		WIN32_FILE_ATTRIBUTE_DATA fa2;
		CHECK( GetFileAttributesEx( "/tmp/ntl_map_selftest.bin", GetFileExInfoStandard, &fa2 ) && fa2.nFileSizeLow == 64 );
		remove( "/tmp/ntl_map_selftest.bin" );
	}
	CHECK( WM_USER == 0x400 );

	// psapi / TCHAR printf / language ids
	HMODULE mod = NULL; DWORD need = 0; char base[64];
	CHECK( EnumProcessModules( GetCurrentProcess(), &mod, sizeof( mod ), &need ) && need == sizeof( HMODULE ) && mod != NULL );
	CHECK( GetModuleBaseName( GetCurrentProcess(), mod, base, sizeof( base ) ) > 0 && strstr( base, "crt" ) != NULL );
	CHECK( GetModuleBaseName( GetCurrentProcess(), mod, base, 3 ) == 2 && strlen( base ) == 2 );
	char tb[8];
	CHECK( [&]( const char* f, ... ) { va_list a; va_start( a, f ); int r = _vsntprintf_s( tb, sizeof( tb ), _TRUNCATE, f, a ); va_end( a ); return r; }( "%s", "1234567890" ) == -1 && !strcmp( tb, "1234567" ) );
	CHECK( MAKELANGID( LANG_ENGLISH, SUBLANG_ENGLISH_US ) == 0x0409 );

	if ( g_failures ) { fprintf( stderr, "%d check(s) failed\n", g_failures ); return 1; }
	printf( "crt_selftest: all checks passed\n" );
	return 0;
}
