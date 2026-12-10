// Self-test for the Linux platform layer (NtlPlatformLinux).
// Build (WSL / Linux):
//   clang++ -std=c++17 -Wall -Wextra -pthread -I.. -I../linux_shim platform_selftest.cpp ../NtlPlatformLinux.cpp -o /tmp/platform_selftest && /tmp/platform_selftest
#include <windows.h>
#include <tchar.h>
#include <crtdbg.h>

#include <string>
#include <vector>
#include <atomic>

// Layout must match Windows (packets and tables are copied as raw bytes).
static_assert( sizeof( BYTE ) == 1, "BYTE" );
static_assert( sizeof( WORD ) == 2, "WORD" );
static_assert( sizeof( DWORD ) == 4, "DWORD" );
static_assert( sizeof( LONG ) == 4, "LONG" );
static_assert( sizeof( ULONG ) == 4, "ULONG" );
static_assert( sizeof( BOOL ) == 4, "BOOL" );
static_assert( sizeof( INT ) == 4, "INT" );
static_assert( sizeof( WCHAR ) == 2, "WCHAR" );
static_assert( sizeof( ULONGLONG ) == 8, "ULONGLONG" );	// QWORD comes from NtlSharedType.h
static_assert( sizeof( __int64 ) == 8, "__int64" );
static_assert( sizeof( LARGE_INTEGER ) == 8, "LARGE_INTEGER" );
static_assert( sizeof( FILETIME ) == 8, "FILETIME" );
static_assert( sizeof( SYSTEMTIME ) == 16, "SYSTEMTIME" );
static_assert( sizeof( DWORD_PTR ) == sizeof( void* ), "DWORD_PTR" );

static int g_failures = 0;
#define CHECK( cond ) do { if ( !( cond ) ) { ++g_failures; fprintf( stderr, "FAIL %s:%d  %s\n", __FILE__, __LINE__, #cond ); } } while ( 0 )

static void TestStrings()
{
	char buf[8];
	CHECK( strcpy_s( buf, "abc" ) == 0 && strcmp( buf, "abc" ) == 0 );
	CHECK( strcpy_s( buf, "0123456789" ) != 0 && buf[0] == '\0' );
	CHECK( strncpy_s( buf, "0123456789", _TRUNCATE ) == STRUNCATE && strcmp( buf, "0123456" ) == 0 );
	CHECK( strcpy_s( buf, "ab" ) == 0 && strcat_s( buf, "cd" ) == 0 && strcmp( buf, "abcd" ) == 0 );
	CHECK( sprintf_s( buf, "%d-%s", 42, "x" ) == 4 && strcmp( buf, "42-x" ) == 0 );
	CHECK( _snprintf_s( buf, _TRUNCATE, "%s", "123456789" ) == -1 && strcmp( buf, "1234567" ) == 0 );
	char big[32];
	CHECK( strcmp( _itoa( -15, big, 10 ), "-15" ) == 0 );
	CHECK( strcmp( _itoa( 255, big, 16 ), "ff" ) == 0 );
	CHECK( strcmp( _i64toa( -9000000000LL, big, 10 ), "-9000000000" ) == 0 );
	CHECK( _stricmp( "HeLLo", "hello" ) == 0 && _strnicmp( "ABCx", "abcy", 3 ) == 0 );
	CHECK( _countof( big ) == 32 );
	CHECK( min( 3, 7u ) == 3u && max( -1, 2.5 ) == 2.5 );
	CHECK( strcmp( _T( "t" ), "t" ) == 0 && _tcslen( _T( "abc" ) ) == 3 );
	CHECK( LOWORD( 0x12345678 ) == 0x5678 && HIWORD( 0x12345678 ) == 0x1234 && MAKELONG( 0x5678, 0x1234 ) == 0x12345678 );
	time_t now = time( NULL );
	struct tm t;
	CHECK( localtime_s( &t, &now ) == 0 && t.tm_year > 100 );
}

static void TestInterlockedAndCS()
{
	volatile LONG v = 0;
	CHECK( InterlockedIncrement( &v ) == 1 && InterlockedDecrement( &v ) == 0 );
	CHECK( InterlockedExchange( &v, 5 ) == 0 && v == 5 );
	CHECK( InterlockedCompareExchange( &v, 9, 5 ) == 5 && v == 9 );
	CHECK( InterlockedCompareExchange( &v, 1, 5 ) == 9 && v == 9 );
	CHECK( InterlockedExchangeAdd( &v, 3 ) == 9 && v == 12 );
	volatile DWORD d = 0;
	CHECK( InterlockedIncrement( &d ) == 1 );

	CRITICAL_SECTION cs;
	InitializeCriticalSection( &cs );
	EnterCriticalSection( &cs );
	EnterCriticalSection( &cs );	// recursive like Win32
	CHECK( TryEnterCriticalSection( &cs ) );
	LeaveCriticalSection( &cs );
	LeaveCriticalSection( &cs );
	LeaveCriticalSection( &cs );
	DeleteCriticalSection( &cs );
}

static DWORD WINAPI ThreadProc( LPVOID p )
{
	HANDLE hGo = (HANDLE)p;
	return WaitForSingleObject( hGo, 5000 ) == WAIT_OBJECT_0 ? 77 : 1;
}

static unsigned __stdcall ThreadProcEx( void* p )
{
	( (std::atomic<int>*)p )->fetch_add( 1 );
	return 5;
}

static void TestEventsAndThreads()
{
	HANDLE hAuto = CreateEvent( NULL, FALSE, FALSE, NULL );
	CHECK( WaitForSingleObject( hAuto, 10 ) == WAIT_TIMEOUT );
	SetEvent( hAuto );
	CHECK( WaitForSingleObject( hAuto, 0 ) == WAIT_OBJECT_0 );
	CHECK( WaitForSingleObject( hAuto, 0 ) == WAIT_TIMEOUT );	// auto reset

	HANDLE hManual = CreateEvent( NULL, TRUE, TRUE, NULL );
	CHECK( WaitForSingleObject( hManual, 0 ) == WAIT_OBJECT_0 );
	CHECK( WaitForSingleObject( hManual, 0 ) == WAIT_OBJECT_0 );	// stays signaled
	ResetEvent( hManual );
	CHECK( WaitForSingleObject( hManual, 0 ) == WAIT_TIMEOUT );

	HANDLE hGo = CreateEvent( NULL, TRUE, FALSE, NULL );
	DWORD tid = 0;
	HANDLE hThread = CreateThread( NULL, 0, ThreadProc, hGo, 0, &tid );
	CHECK( hThread != NULL && tid != 0 && tid != GetCurrentThreadId() );
	CHECK( WaitForSingleObject( hThread, 20 ) == WAIT_TIMEOUT );
	DWORD code = 0;
	CHECK( GetExitCodeThread( hThread, &code ) && code == STILL_ACTIVE );
	SetEvent( hGo );
	CHECK( WaitForSingleObject( hThread, 5000 ) == WAIT_OBJECT_0 );
	CHECK( GetExitCodeThread( hThread, &code ) && code == 77 );
	CloseHandle( hThread );

	std::atomic<int> counter( 0 );
	HANDLE th[4];
	for ( int i = 0; i < 4; ++i ) th[i] = (HANDLE)_beginthreadex( NULL, 0, ThreadProcEx, &counter, CREATE_SUSPENDED, NULL );
	CHECK( WaitForMultipleObjects( 4, th, TRUE, 20 ) == WAIT_TIMEOUT );
	for ( int i = 0; i < 4; ++i ) ResumeThread( th[i] );
	CHECK( WaitForMultipleObjects( 4, th, TRUE, 5000 ) == WAIT_OBJECT_0 );
	CHECK( counter.load() == 4 );
	for ( int i = 0; i < 4; ++i ) CloseHandle( th[i] );

	// Closing a running thread's handle must not block or crash
	HANDLE hGo2 = CreateEvent( NULL, TRUE, FALSE, NULL );
	HANDLE hDetached = CreateThread( NULL, 0, ThreadProc, hGo2, 0, NULL );
	CloseHandle( hDetached );
	SetEvent( hGo2 );
	Sleep( 50 );

	CloseHandle( hAuto );
	CloseHandle( hManual );
	CloseHandle( hGo );
	CloseHandle( hGo2 );
}

static void TestTime()
{
	DWORD a = GetTickCount();
	Sleep( 20 );
	DWORD b = GetTickCount();
	CHECK( b - a >= 15 && b - a < 1000 );
	LARGE_INTEGER f, c1, c2;
	CHECK( QueryPerformanceFrequency( &f ) && f.QuadPart == 1000000000LL );
	QueryPerformanceCounter( &c1 );
	QueryPerformanceCounter( &c2 );
	CHECK( c2.QuadPart >= c1.QuadPart );

	SYSTEMTIME st, st2;
	GetSystemTime( &st );
	FILETIME ft;
	CHECK( SystemTimeToFileTime( &st, &ft ) );
	CHECK( FileTimeToSystemTime( &ft, &st2 ) );
	CHECK( st.wYear == st2.wYear && st.wMonth == st2.wMonth && st.wDay == st2.wDay && st.wHour == st2.wHour
		&& st.wMinute == st2.wMinute && st.wSecond == st2.wSecond && st.wMilliseconds == st2.wMilliseconds );
	CHECK( st.wYear >= 2024 );
}

static void TestFilesAndIni( const std::string& dir )
{
	std::string sub = dir + "\\sub";	// backslashes must work
	CHECK( CreateDirectory( sub.c_str(), NULL ) || GetLastError() == ERROR_ALREADY_EXISTS );
	CHECK( GetFileAttributes( sub.c_str() ) & FILE_ATTRIBUTE_DIRECTORY );

	std::string file = sub + "\\Data.BIN";
	HANDLE h = CreateFile( file.c_str(), GENERIC_READ | GENERIC_WRITE, 0, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL );
	CHECK( h != INVALID_HANDLE_VALUE );
	DWORD w = 0, r = 0;
	CHECK( WriteFile( h, "hello world", 11, &w, NULL ) && w == 11 );
	CHECK( GetFileSize( h, NULL ) == 11 );
	CHECK( SetFilePointer( h, 6, NULL, FILE_BEGIN ) == 6 );
	char rb[16] = { 0 };
	CHECK( ReadFile( h, rb, 16, &r, NULL ) && r == 5 && strcmp( rb, "world" ) == 0 );
	CloseHandle( h );

	FILE* fp = NULL;
	CHECK( fopen_s( &fp, file.c_str(), "rt" ) == 0 && fp );
	if ( fp ) fclose( fp );

	WIN32_FIND_DATA fd;
	HANDLE hf = FindFirstFile( ( sub + "\\*.bin" ).c_str(), &fd );	// case-insensitive like Windows
	CHECK( hf != INVALID_HANDLE_VALUE && strcmp( fd.cFileName, "Data.BIN" ) == 0 && fd.nFileSizeLow == 11 );
	CHECK( !FindNextFile( hf, &fd ) && GetLastError() == ERROR_NO_MORE_FILES );
	FindClose( hf );
	int n = 0;
	hf = FindFirstFile( ( dir + "/*.*" ).c_str(), &fd );
	if ( hf != INVALID_HANDLE_VALUE ) { do { ++n; } while ( FindNextFile( hf, &fd ) ); FindClose( hf ); }
	CHECK( n >= 3 );	// ".", "..", "sub" (Windows lists the dot entries too)

	std::string moved = sub + "/moved.bin";
	CHECK( MoveFileEx( file.c_str(), moved.c_str(), MOVEFILE_REPLACE_EXISTING ) );
	CHECK( CopyFile( moved.c_str(), file.c_str(), TRUE ) );
	CHECK( !CopyFile( moved.c_str(), file.c_str(), TRUE ) );
	CHECK( DeleteFile( moved.c_str() ) && DeleteFile( file.c_str() ) );

	std::string ini = dir + "/server.ini";
	{
		FILE* f = fopen( ini.c_str(), "wb" );
		fputs( "\xEF\xBB\xBF; comment\r\n[Navigator]\r\nEnableNavigator = 1\r\nDataPath=\"./resource\\server_data\"\r\n\r\n[GAMECONFIG]\r\nMaxLevel=70 ; tail\r\nHex=0x10\r\n", f );
		fclose( f );
	}
	char out[128];
	CHECK( GetPrivateProfileString( "navigator", "datapath", "", out, sizeof( out ), ini.c_str() ) == strlen( "./resource\\server_data" ) && strcmp( out, "./resource\\server_data" ) == 0 );
	CHECK( GetPrivateProfileInt( "Navigator", "EnableNavigator", 0, ini.c_str() ) == 1 );
	CHECK( GetPrivateProfileInt( "GAMECONFIG", "MaxLevel", 0, ini.c_str() ) == 70 );
	CHECK( GetPrivateProfileInt( "GAMECONFIG", "Hex", 0, ini.c_str() ) == 16 );
	CHECK( GetPrivateProfileInt( "GAMECONFIG", "Missing", 9, ini.c_str() ) == 9 );
	CHECK( GetPrivateProfileString( "Nope", "x", " def ", out, sizeof( out ), ini.c_str() ) == 3 && strcmp( out, "def" ) == 0 );
	CHECK( WritePrivateProfileString( "GAMECONFIG", "MaxLevel", "80", ini.c_str() ) );
	CHECK( WritePrivateProfileString( "New", "Key", "v", ini.c_str() ) );
	CHECK( GetPrivateProfileInt( "GAMECONFIG", "MaxLevel", 0, ini.c_str() ) == 80 );
	CHECK( GetPrivateProfileString( "New", "Key", "", out, sizeof( out ), ini.c_str() ) == 1 );
	CHECK( GetPrivateProfileInt( "Navigator", "EnableNavigator", 0, ini.c_str() ) == 1 );
	char sec[256];
	DWORD len = GetPrivateProfileSection( "Navigator", sec, sizeof( sec ), ini.c_str() );
	CHECK( len > 0 && strcmp( sec, "EnableNavigator=1" ) == 0 );
	DeleteFile( ini.c_str() );
	RemoveDirectory( sub.c_str() );

	char exe[MAX_PATH];
	CHECK( GetModuleFileName( NULL, exe, MAX_PATH ) > 0 && exe[0] == '/' );
	SYSTEM_INFO si;
	GetSystemInfo( &si );
	CHECK( si.dwNumberOfProcessors >= 1 );
	MEMORYSTATUSEX ms;
	ms.dwLength = sizeof( ms );
	CHECK( GlobalMemoryStatusEx( &ms ) && ms.ullTotalPhys > 0 );
}

int main( int argc, char** argv )
{
	std::string dir = argc > 1 ? argv[1] : "/tmp/ntlplatform_selftest";
	CreateDirectory( dir.c_str(), NULL );
	TestStrings();
	TestInterlockedAndCS();
	TestEventsAndThreads();
	TestTime();
	TestFilesAndIni( dir );
	RemoveDirectory( dir.c_str() );
	if ( g_failures ) { fprintf( stderr, "%d check(s) failed\n", g_failures ); return 1; }
	printf( "platform_selftest: all checks passed\n" );
	return 0;
}
