// Self-test for NtlWide on Linux (char16_t wide CRT with MSVC semantics).
//   clang++ -std=c++17 -Wall -pthread -I.. -I../linux_shim wide_selftest.cpp ../NtlWideLinux.cpp ../NtlPlatformLinux.cpp -o /tmp/wide_selftest && /tmp/wide_selftest
#include <windows.h>
#include <string>

static int g_failures = 0;
#define CHECK( cond ) do { if ( !( cond ) ) { ++g_failures; fprintf( stderr, "FAIL %s:%d  %s\n", __FILE__, __LINE__, #cond ); } } while ( 0 )

static bool Eq( const WCHAR* a, const WCHAR* b ) { return wcscmp( a, b ) == 0; }

// A packet-like struct must keep the Windows layout.
#pragma pack( push, 1 )
struct sTEST_PACKET
{
	WORD	wOpCode;
	WCHAR	awchName[16 + 1];
	DWORD	dwValue;
};
#pragma pack( pop )
static_assert( sizeof( sTEST_PACKET ) == 2 + 34 + 4, "packet layout" );
static_assert( sizeof( NTL_W( "ab" ) ) == 6, "NTL_W literal is UTF-16" );

int main()
{
	// basics
	WCHAR buf[16];
	CHECK( wcslen( NTL_W( "hello" ) ) == 5 );
	CHECK( wcscpy_s( buf, NTL_W( "abc" ) ) == 0 && Eq( buf, NTL_W( "abc" ) ) );
	CHECK( wcscpy_s( buf, NTL_W( "0123456789abcdefXYZ" ) ) != 0 && buf[0] == 0 );
	CHECK( wcsncpy_s( buf, NTL_W( "0123456789abcdefXYZ" ), _TRUNCATE ) == STRUNCATE && wcslen( buf ) == 15 );
	CHECK( wcsncpy_s( buf, NTL_W( "abcdef" ), 3 ) == 0 && Eq( buf, NTL_W( "abc" ) ) );
	CHECK( wcscat_s( buf, NTL_W( "de" ) ) == 0 && Eq( buf, NTL_W( "abcde" ) ) );
	CHECK( wcscmp( NTL_W( "a" ), NTL_W( "b" ) ) < 0 && wcsncmp( NTL_W( "abX" ), NTL_W( "abY" ), 2 ) == 0 );
	CHECK( _wcsicmp( NTL_W( "ÁrBoL" ), NTL_W( "árbol" ) ) == 0 );
	CHECK( _wcsicmp( NTL_W( "Ñandú" ), NTL_W( "ÑANDÚ" ) ) == 0 );
	CHECK( _wcsicmp( NTL_W( "Гоку" ), NTL_W( "ГОКУ" ) ) == 0 );
	CHECK( wcschr( NTL_W( "abc" ), u'b' ) != NULL && wcsstr( NTL_W( "xxabcxx" ), NTL_W( "abc" ) ) != NULL );
	CHECK( _wtoi( NTL_W( "  -42abc" ) ) == -42 && _wtoi64( NTL_W( "9000000000" ) ) == 9000000000LL && _wtof( NTL_W( "2.5" ) ) == 2.5 );
	WCHAR* end = NULL;
	CHECK( wcstol( NTL_W( "0x1Fz" ), &end, 16 ) == 31 && *end == u'z' );

	// formatting: %s is wide, %S narrow, I64, width/precision in UTF-16 units
	WCHAR out[128];
	CHECK( swprintf_s( out, NTL_W( "%s=%d" ), NTL_W( "lvl" ), 70 ) == 6 && Eq( out, NTL_W( "lvl=70" ) ) );
	CHECK( swprintf_s( out, NTL_W( "[%S|%hs|%ls]" ), "nar", "row", NTL_W( "wide" ) ) > 0 && Eq( out, NTL_W( "[nar|row|wide]" ) ) );
	CHECK( swprintf_s( out, NTL_W( "%I64d %I64u %llu" ), -9000000000LL, 18000000000ULL, 7ULL ) > 0 && Eq( out, NTL_W( "-9000000000 18000000000 7" ) ) );
	CHECK( swprintf_s( out, NTL_W( "%5s|%-5s|%.2s" ), NTL_W( "ab" ), NTL_W( "cd" ), NTL_W( "xyz" ) ) > 0 && Eq( out, NTL_W( "   ab|cd   |xy" ) ) );
	CHECK( swprintf_s( out, NTL_W( "%c%c%C" ), u'Ñ', u'x', 'n' ) == 3 && Eq( out, NTL_W( "Ñxn" ) ) );
	CHECK( swprintf_s( out, NTL_W( "%04X %.3f %%" ), 255u, 1.5 ) > 0 && Eq( out, NTL_W( "00FF 1.500 %" ) ) );
	CHECK( swprintf_s( out, NTL_W( "%*d|%-*d" ), 4, 7, 3, 8 ) > 0 && Eq( out, NTL_W( "   7|8  " ) ) );
	CHECK( swprintf_s( out, NTL_W( "%s" ), (const WCHAR*)NULL ) > 0 && Eq( out, NTL_W( "(null)" ) ) );
	WCHAR small[4];
	CHECK( swprintf_s( small, 4, NTL_W( "%s" ), NTL_W( "toolong" ) ) == -1 && small[0] == 0 );
	CHECK( _snwprintf_s( small, _TRUNCATE, NTL_W( "%s" ), NTL_W( "toolong" ) ) == -1 && Eq( small, NTL_W( "too" ) ) );
	CHECK( swprintf( out, 128, NTL_W( "%d-%s" ), 1, NTL_W( "x" ) ) == 3 );
	CHECK( swprintf( out, NTL_W( "%d" ), 12 ) == 2 && Eq( out, NTL_W( "12" ) ) );

	// packet copy keeps 2-byte chars
	sTEST_PACKET pkt;
	memset( &pkt, 0, sizeof( pkt ) );
	wcsncpy_s( pkt.awchName, NTL_W( "Tester" ), _TRUNCATE );
	const BYTE* raw = (const BYTE*)pkt.awchName;
	CHECK( raw[0] == 'K' && raw[1] == 0 && raw[2] == 'a' && raw[3] == 0 );

	// conversions
	const char* utf8 = "Mañana 気 \xF0\x9F\x90\x89";	// includes a non-BMP char (surrogate pair)
	int need = MultiByteToWideChar( CP_UTF8, 0, utf8, -1, NULL, 0 );
	std::u16string w( (size_t)need, 0 );
	CHECK( MultiByteToWideChar( CP_UTF8, 0, utf8, -1, &w[0], need ) == need );
	CHECK( w[2] == u'ñ' && w[7] == 0x6C17 && w[9] >= 0xD800 && w[9] <= 0xDBFF && w[need - 1] == 0 );
	int back = WideCharToMultiByte( CP_UTF8, 0, w.c_str(), -1, NULL, 0, NULL, NULL );
	std::string u( (size_t)back, 0 );
	CHECK( WideCharToMultiByte( CP_UTF8, 0, w.c_str(), -1, &u[0], back, NULL, NULL ) == back && strcmp( u.c_str(), utf8 ) == 0 );

	const char latin1[] = { 'C', 'a', (char)0xF1, 'a', 0 };	// "Caña" in CP1252
	WCHAR wl[8];
	CHECK( MultiByteToWideChar( 1252, 0, latin1, -1, wl, 8 ) == 5 && wl[2] == u'ñ' );
	char nb[8];
	CHECK( WideCharToMultiByte( CP_ACP, 0, wl, -1, nb, 8, NULL, NULL ) == 5 && (unsigned char)nb[2] == 0xF1 );
	const char gbk[] = { (char)0xC4, (char)0xE3, (char)0xBA, (char)0xC3, 0 };	// "你好" in CP936
	WCHAR wg[8];
	CHECK( MultiByteToWideChar( 936, 0, gbk, -1, wg, 8 ) == 3 && wg[0] == 0x4F60 && wg[1] == 0x597D );
	CHECK( NtlUtf16ToUtf8( NTL_W( "Goku" ) ) == "Goku" && NtlUtf8ToUtf16( "Vegeta" ) == NTL_W( "Vegeta" ) );
	NtlWString ws = NTL_W( "abc" );
	CHECK( ws.size() == 3 );

	if ( g_failures ) { fprintf( stderr, "%d check(s) failed\n", g_failures ); return 1; }
	printf( "wide_selftest: all checks passed\n" );
	return 0;
}
