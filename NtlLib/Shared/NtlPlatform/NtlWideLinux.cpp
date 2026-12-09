//*****************************************************************************
// NtlWideLinux.cpp - char16_t wide CRT for Linux (see NtlWide.h)
//*****************************************************************************
#if !defined(_WIN32)

#include "NtlPlatform.h"

#include <string>
#include <vector>
#include <mutex>
#include <iconv.h>
#include <wctype.h>

//=============================================================================
// UTF-8 <-> UTF-16
//=============================================================================
static size_t U16Len( const char16_t* s, size_t len )
{
	if ( len != (size_t)-1 ) return len;
	size_t n = 0;
	while ( s[n] ) ++n;
	return n;
}

std::string NtlUtf16ToUtf8( const char16_t* s, size_t len )
{
	std::string out;
	if ( !s ) return out;
	len = U16Len( s, len );
	out.reserve( len );
	for ( size_t i = 0; i < len; ++i )
	{
		uint32_t c = s[i];
		if ( c >= 0xD800 && c <= 0xDBFF && i + 1 < len && s[i + 1] >= 0xDC00 && s[i + 1] <= 0xDFFF )
		{
			c = 0x10000 + ( ( c - 0xD800 ) << 10 ) + ( s[i + 1] - 0xDC00 );
			++i;
		}
		else if ( c >= 0xD800 && c <= 0xDFFF )
			c = 0xFFFD;	// unpaired surrogate
		if ( c < 0x80 ) out += (char)c;
		else if ( c < 0x800 ) { out += (char)( 0xC0 | ( c >> 6 ) ); out += (char)( 0x80 | ( c & 0x3F ) ); }
		else if ( c < 0x10000 ) { out += (char)( 0xE0 | ( c >> 12 ) ); out += (char)( 0x80 | ( ( c >> 6 ) & 0x3F ) ); out += (char)( 0x80 | ( c & 0x3F ) ); }
		else { out += (char)( 0xF0 | ( c >> 18 ) ); out += (char)( 0x80 | ( ( c >> 12 ) & 0x3F ) ); out += (char)( 0x80 | ( ( c >> 6 ) & 0x3F ) ); out += (char)( 0x80 | ( c & 0x3F ) ); }
	}
	return out;
}

// Decodes UTF-8; invalid sequences become U+FFFD. *pInvalid is set when any was found.
static std::u16string Utf8ToUtf16Impl( const char* s, size_t len, bool* pInvalid )
{
	std::u16string out;
	if ( pInvalid ) *pInvalid = false;
	if ( !s ) return out;
	if ( len == (size_t)-1 ) len = strlen( s );
	out.reserve( len );
	const unsigned char* p = (const unsigned char*)s;
	size_t i = 0;
	while ( i < len )
	{
		uint32_t c = p[i];
		size_t extra = 0;
		uint32_t minVal = 0;
		if ( c < 0x80 ) { out += (char16_t)c; ++i; continue; }
		else if ( ( c & 0xE0 ) == 0xC0 ) { extra = 1; c &= 0x1F; minVal = 0x80; }
		else if ( ( c & 0xF0 ) == 0xE0 ) { extra = 2; c &= 0x0F; minVal = 0x800; }
		else if ( ( c & 0xF8 ) == 0xF0 ) { extra = 3; c &= 0x07; minVal = 0x10000; }
		else { out += (char16_t)0xFFFD; ++i; if ( pInvalid ) *pInvalid = true; continue; }
		bool ok = true;
		for ( size_t k = 1; ok && k <= extra; ++k )
		{
			if ( i + k >= len || ( p[i + k] & 0xC0 ) != 0x80 ) ok = false;
			else c = ( c << 6 ) | ( p[i + k] & 0x3F );
		}
		if ( !ok || c < minVal || c > 0x10FFFF || ( c >= 0xD800 && c <= 0xDFFF ) )
		{
			out += (char16_t)0xFFFD;
			++i;
			if ( pInvalid ) *pInvalid = true;
			continue;
		}
		i += extra + 1;
		if ( c >= 0x10000 )
		{
			c -= 0x10000;
			out += (char16_t)( 0xD800 + ( c >> 10 ) );
			out += (char16_t)( 0xDC00 + ( c & 0x3FF ) );
		}
		else
			out += (char16_t)c;
	}
	return out;
}

std::u16string NtlUtf8ToUtf16( const char* s, size_t len ) { return Utf8ToUtf16Impl( s, len, NULL ); }

//=============================================================================
// Code pages
//=============================================================================
static UINT ActiveCodePage( void )
{
	static UINT s_acp = 0;
	if ( s_acp == 0 )
	{
		const char* v = getenv( "DBO_ACP" );
		long n = v ? strtol( v, NULL, 10 ) : 0;
		s_acp = n > 0 ? (UINT)n : 1252;
	}
	return s_acp;
}

UINT GetACP( void )		{ return ActiveCodePage(); }
UINT GetOEMCP( void )	{ return ActiveCodePage(); }

static UINT ResolveCodePage( UINT cp )
{
	if ( cp == CP_ACP || cp == CP_OEMCP || cp == CP_THREAD_ACP ) return ActiveCodePage();
	return cp;
}

static bool IconvConvert( const char* from, const char* to, const char* in, size_t inBytes, std::string& out )
{
	iconv_t cd = iconv_open( to, from );
	if ( cd == (iconv_t)-1 ) return false;
	out.assign( inBytes * 4 + 16, '\0' );
	char* inp = const_cast<char*>( in );
	char* outp = &out[0];
	size_t inLeft = inBytes, outLeft = out.size();
	bool ok = true;
	while ( inLeft > 0 )
	{
		if ( iconv( cd, &inp, &inLeft, &outp, &outLeft ) == (size_t)-1 )
		{
			if ( errno == EILSEQ || errno == EINVAL )
			{
				// skip one bad byte, emit '?' like Windows' default replacement
				++inp; --inLeft;
				ok = false;
				if ( outLeft >= 2 )
				{
					if ( strncmp( to, "UTF-16", 6 ) == 0 ) { *outp++ = '?'; *outp++ = 0; outLeft -= 2; }
					else { *outp++ = '?'; --outLeft; }
				}
				continue;
			}
			ok = false;
			break;
		}
	}
	out.resize( out.size() - outLeft );
	iconv_close( cd );
	return ok;
}

static std::string CodePageName( UINT cp )
{
	char name[32];
	snprintf( name, sizeof( name ), "CP%u", cp );
	return name;
}

int MultiByteToWideChar( UINT codePage, DWORD flags, const char* src, int srcLen, char16_t* dst, int dstLen )
{
	if ( !src || dstLen < 0 || ( dstLen > 0 && !dst ) ) { SetLastError( ERROR_INVALID_PARAMETER ); return 0; }
	size_t len = srcLen < 0 ? strlen( src ) + 1 : (size_t)srcLen;	// -1 includes the terminator
	UINT cp = ResolveCodePage( codePage );
	std::u16string w;
	if ( cp == CP_UTF8 )
	{
		bool invalid = false;
		w = Utf8ToUtf16Impl( src, len, &invalid );
		if ( invalid && ( flags & MB_ERR_INVALID_CHARS ) ) { SetLastError( 1113 /*ERROR_NO_UNICODE_TRANSLATION*/ ); return 0; }
	}
	else
	{
		std::string raw;
		bool ok = IconvConvert( CodePageName( cp ).c_str(), "UTF-16LE", src, len, raw );
		if ( !ok && ( flags & MB_ERR_INVALID_CHARS ) ) { SetLastError( 1113 ); return 0; }
		w.assign( (const char16_t*)raw.data(), raw.size() / 2 );
	}
	if ( dstLen == 0 ) return (int)w.size();
	if ( (int)w.size() > dstLen ) { SetLastError( ERROR_INSUFFICIENT_BUFFER ); return 0; }
	memcpy( dst, w.data(), w.size() * sizeof( char16_t ) );
	return (int)w.size();
}

int WideCharToMultiByte( UINT codePage, DWORD, const char16_t* src, int srcLen, char* dst, int dstLen, const char*, BOOL* usedDefault )
{
	if ( !src || dstLen < 0 || ( dstLen > 0 && !dst ) ) { SetLastError( ERROR_INVALID_PARAMETER ); return 0; }
	size_t len = srcLen < 0 ? U16Len( src, (size_t)-1 ) + 1 : (size_t)srcLen;
	UINT cp = ResolveCodePage( codePage );
	std::string out;
	if ( usedDefault ) *usedDefault = FALSE;
	if ( cp == CP_UTF8 )
		out = NtlUtf16ToUtf8( src, len );
	else
	{
		bool ok = IconvConvert( "UTF-16LE", ( CodePageName( cp ) + "//TRANSLIT" ).c_str(), (const char*)src, len * 2, out );
		if ( !ok && usedDefault ) *usedDefault = TRUE;
	}
	if ( dstLen == 0 ) return (int)out.size();
	if ( (int)out.size() > dstLen ) { SetLastError( ERROR_INSUFFICIENT_BUFFER ); return 0; }
	memcpy( dst, out.data(), out.size() );
	return (int)out.size();
}

//=============================================================================
// Character classes (ASCII, Latin-1, Latin Extended-A, Greek, Cyrillic)
//=============================================================================
char16_t towlower( char16_t c )
{
	if ( c >= 'A' && c <= 'Z' ) return (char16_t)( c + 32 );
	if ( c < 0x80 ) return c;
	if ( ( c >= 0xC0 && c <= 0xDE && c != 0xD7 ) ) return (char16_t)( c + 32 );
	if ( c >= 0x100 && c <= 0x17F && c != 0x130 && c != 0x131 && c != 0x138 && c != 0x149 && c != 0x17F )
	{
		bool oddLower = ( c >= 0x139 && c <= 0x148 ) || ( c >= 0x179 && c <= 0x17E );
		if ( oddLower ) return ( c & 1 ) ? (char16_t)( c + 1 ) : c;
		return ( c & 1 ) ? c : (char16_t)( c + 1 );
	}
	if ( c >= 0x391 && c <= 0x3AB && c != 0x3A2 ) return (char16_t)( c + 32 );
	if ( c >= 0x410 && c <= 0x42F ) return (char16_t)( c + 32 );
	if ( c >= 0x400 && c <= 0x40F ) return (char16_t)( c + 80 );
	return c;
}

char16_t towupper( char16_t c )
{
	if ( c >= 'a' && c <= 'z' ) return (char16_t)( c - 32 );
	if ( c < 0x80 ) return c;
	if ( c >= 0xE0 && c <= 0xFE && c != 0xF7 ) return (char16_t)( c - 32 );
	if ( c >= 0x100 && c <= 0x17F && c != 0x130 && c != 0x131 && c != 0x138 && c != 0x149 && c != 0x17F )
	{
		bool oddLower = ( c >= 0x139 && c <= 0x148 ) || ( c >= 0x179 && c <= 0x17E );
		if ( oddLower ) return ( c & 1 ) ? c : (char16_t)( c - 1 );
		return ( c & 1 ) ? (char16_t)( c - 1 ) : c;
	}
	if ( c >= 0x3B1 && c <= 0x3CB && c != 0x3C2 ) return (char16_t)( c - 32 );
	if ( c >= 0x430 && c <= 0x44F ) return (char16_t)( c - 32 );
	if ( c >= 0x450 && c <= 0x45F ) return (char16_t)( c - 80 );
	return c;
}

int iswspace( char16_t c )	{ return c == ' ' || ( c >= 0x09 && c <= 0x0D ) || c == 0xA0 || c == 0x3000 || c == 0xFEFF || ( c >= 0x2000 && c <= 0x200A ) || c == 0x2028 || c == 0x2029; }
int iswdigit( char16_t c )	{ return c >= '0' && c <= '9'; }
int iswalpha( char16_t c )	{ return ( c >= 'A' && c <= 'Z' ) || ( c >= 'a' && c <= 'z' ) || ( c >= 0xC0 && c != 0xD7 && c != 0xF7 && !iswspace( c ) && !( c >= 0x2000 && c <= 0x206F ) && !( c >= 0x3000 && c <= 0x303F ) ); }
int iswalnum( char16_t c )	{ return iswdigit( c ) || iswalpha( c ); }

//=============================================================================
// String functions
//=============================================================================
size_t wcslen( const char16_t* s )							{ size_t n = 0; while ( s[n] ) ++n; return n; }
size_t wcsnlen( const char16_t* s, size_t maxCount )		{ size_t n = 0; while ( n < maxCount && s[n] ) ++n; return n; }
size_t wcsnlen_s( const char16_t* s, size_t maxCount )		{ return s ? wcsnlen( s, maxCount ) : 0; }

int wcscmp( const char16_t* a, const char16_t* b )
{
	while ( *a && *a == *b ) { ++a; ++b; }
	return (int)*a - (int)*b;
}

int wcsncmp( const char16_t* a, const char16_t* b, size_t n )
{
	for ( ; n > 0; --n, ++a, ++b )
	{
		if ( *a != *b ) return (int)*a - (int)*b;
		if ( !*a ) return 0;
	}
	return 0;
}

int _wcsnicmp( const char16_t* a, const char16_t* b, size_t n )
{
	for ( ; n > 0; --n, ++a, ++b )
	{
		char16_t x = towlower( *a ), y = towlower( *b );
		if ( x != y ) return (int)x - (int)y;
		if ( !x ) return 0;
	}
	return 0;
}

int _wcsicmp( const char16_t* a, const char16_t* b ) { return _wcsnicmp( a, b, (size_t)-1 ); }

char16_t* wcscpy( char16_t* dst, const char16_t* src )					{ char16_t* d = dst; while ( ( *d++ = *src++ ) ) {} return dst; }
char16_t* wcsncpy( char16_t* dst, const char16_t* src, size_t n )		{ size_t i = 0; for ( ; i < n && src[i]; ++i ) dst[i] = src[i]; for ( ; i < n; ++i ) dst[i] = 0; return dst; }
char16_t* wcscat( char16_t* dst, const char16_t* src )					{ wcscpy( dst + wcslen( dst ), src ); return dst; }
const char16_t* wcschr( const char16_t* s, char16_t c )					{ for ( ;; ++s ) { if ( *s == c ) return s; if ( !*s ) return NULL; } }
char16_t* wcschr( char16_t* s, char16_t c )								{ return const_cast<char16_t*>( wcschr( (const char16_t*)s, c ) ); }
const char16_t* wcsrchr( const char16_t* s, char16_t c )				{ const char16_t* r = NULL; for ( ;; ++s ) { if ( *s == c ) r = s; if ( !*s ) return r; } }
char16_t* wcsrchr( char16_t* s, char16_t c )							{ return const_cast<char16_t*>( wcsrchr( (const char16_t*)s, c ) ); }
const char16_t* wcsstr( const char16_t* s, const char16_t* sub )
{
	size_t n = wcslen( sub );
	if ( n == 0 ) return s;
	for ( ; *s; ++s ) if ( *s == *sub && wcsncmp( s, sub, n ) == 0 ) return s;
	return NULL;
}
char16_t* wcsstr( char16_t* s, const char16_t* sub )					{ return const_cast<char16_t*>( wcsstr( (const char16_t*)s, sub ) ); }
char16_t* _wcslwr( char16_t* s )										{ for ( char16_t* p = s; p && *p; ++p ) *p = towlower( *p ); return s; }
char16_t* _wcsupr( char16_t* s )										{ for ( char16_t* p = s; p && *p; ++p ) *p = towupper( *p ); return s; }
char16_t* wmemcpy( char16_t* dst, const char16_t* src, size_t n )		{ memcpy( dst, src, n * sizeof( char16_t ) ); return dst; }
char16_t* wmemmove( char16_t* dst, const char16_t* src, size_t n )		{ memmove( dst, src, n * sizeof( char16_t ) ); return dst; }
char16_t* wmemset( char16_t* dst, char16_t c, size_t n )				{ for ( size_t i = 0; i < n; ++i ) dst[i] = c; return dst; }
int wmemcmp( const char16_t* a, const char16_t* b, size_t n )			{ for ( size_t i = 0; i < n; ++i ) if ( a[i] != b[i] ) return (int)a[i] - (int)b[i]; return 0; }

static void WideInvalidParameter( const char* func ) { fprintf( stderr, "[NtlWide] %s: invalid parameter or buffer too small\n", func ); }

errno_t wcscpy_s( char16_t* dst, size_t size, const char16_t* src )
{
	if ( !dst || size == 0 ) { WideInvalidParameter( "wcscpy_s" ); return EINVAL; }
	if ( !src ) { dst[0] = 0; WideInvalidParameter( "wcscpy_s" ); return EINVAL; }
	size_t len = wcslen( src );
	if ( len >= size ) { dst[0] = 0; WideInvalidParameter( "wcscpy_s" ); return ERANGE; }
	memcpy( dst, src, ( len + 1 ) * sizeof( char16_t ) );
	return 0;
}

errno_t wcsncpy_s( char16_t* dst, size_t size, const char16_t* src, size_t count )
{
	if ( !dst || size == 0 ) { WideInvalidParameter( "wcsncpy_s" ); return EINVAL; }
	if ( !src ) { dst[0] = 0; return count == 0 ? 0 : EINVAL; }
	size_t len = wcsnlen( src, count == _TRUNCATE ? size : count );
	if ( count == _TRUNCATE )
	{
		if ( len >= size ) { memcpy( dst, src, ( size - 1 ) * sizeof( char16_t ) ); dst[size - 1] = 0; return STRUNCATE; }
	}
	else if ( len >= size ) { dst[0] = 0; WideInvalidParameter( "wcsncpy_s" ); return ERANGE; }
	memcpy( dst, src, len * sizeof( char16_t ) );
	dst[len] = 0;
	return 0;
}

errno_t wcscat_s( char16_t* dst, size_t size, const char16_t* src )
{
	if ( !dst || size == 0 ) { WideInvalidParameter( "wcscat_s" ); return EINVAL; }
	size_t cur = wcsnlen( dst, size );
	if ( cur == size ) { dst[0] = 0; WideInvalidParameter( "wcscat_s" ); return EINVAL; }
	errno_t r = wcscpy_s( dst + cur, size - cur, src );
	if ( r ) dst[0] = 0;
	return r;
}

errno_t wcsncat_s( char16_t* dst, size_t size, const char16_t* src, size_t count )
{
	if ( !dst || size == 0 ) { WideInvalidParameter( "wcsncat_s" ); return EINVAL; }
	size_t cur = wcsnlen( dst, size );
	if ( cur == size ) { dst[0] = 0; WideInvalidParameter( "wcsncat_s" ); return EINVAL; }
	errno_t r = wcsncpy_s( dst + cur, size - cur, src, count );
	if ( r != 0 && r != STRUNCATE ) dst[0] = 0;
	return r;
}

errno_t _wcslwr_s( char16_t* s, size_t size ) { if ( !s || wcsnlen( s, size ) == size ) return EINVAL; _wcslwr( s ); return 0; }
errno_t _wcsupr_s( char16_t* s, size_t size ) { if ( !s || wcsnlen( s, size ) == size ) return EINVAL; _wcsupr( s ); return 0; }

// Numbers: only ASCII digits/signs matter, so convert the leading part to narrow.
static std::string NarrowNumberPrefix( const char16_t* s )
{
	std::string n;
	if ( !s ) return n;
	for ( ; *s && n.size() < 128; ++s ) { if ( *s >= 0x80 ) break; n += (char)*s; }
	return n;
}

template <typename T, typename F>
static T WideToNumber( const char16_t* s, char16_t** end, F parse )
{
	std::string n = NarrowNumberPrefix( s );
	char* e = NULL;
	T v = parse( n.c_str(), &e );
	if ( end ) *end = const_cast<char16_t*>( s ) + ( e - n.c_str() );
	return v;
}

long wcstol( const char16_t* s, char16_t** end, int base )				{ return WideToNumber<long>( s, end, [base]( const char* p, char** e ) { return strtol( p, e, base ); } ); }
unsigned long wcstoul( const char16_t* s, char16_t** end, int base )	{ return WideToNumber<unsigned long>( s, end, [base]( const char* p, char** e ) { return strtoul( p, e, base ); } ); }
long long wcstoll( const char16_t* s, char16_t** end, int base )		{ return WideToNumber<long long>( s, end, [base]( const char* p, char** e ) { return strtoll( p, e, base ); } ); }
double wcstod( const char16_t* s, char16_t** end )						{ return WideToNumber<double>( s, end, []( const char* p, char** e ) { return strtod( p, e ); } ); }
int _wtoi( const char16_t* s )				{ return (int)wcstol( s, NULL, 10 ); }
long _wtol( const char16_t* s )				{ return wcstol( s, NULL, 10 ); }
long long _wtoi64( const char16_t* s )		{ return wcstoll( s, NULL, 10 ); }
double _wtof( const char16_t* s )			{ return wcstod( s, NULL ); }

static char16_t* WidenAscii( const char* in, char16_t* out ) { size_t i = 0; for ( ; in[i]; ++i ) out[i] = (char16_t)(unsigned char)in[i]; out[i] = 0; return out; }
char16_t* _itow( int value, char16_t* buf, int radix )			{ char t[72]; _itoa( value, t, radix ); return WidenAscii( t, buf ); }
char16_t* _i64tow( long long value, char16_t* buf, int radix )	{ char t[72]; _i64toa( value, t, radix ); return WidenAscii( t, buf ); }
errno_t _itow_s( int value, char16_t* buf, size_t size, int radix )
{
	char t[72];
	_itoa( value, t, radix );
	if ( !buf || strlen( t ) + 1 > size ) { if ( buf && size ) buf[0] = 0; return ERANGE; }
	WidenAscii( t, buf );
	return 0;
}

//=============================================================================
// Formatting (MSVC wide printf semantics)
//=============================================================================
namespace
{
	struct sWideOut
	{
		char16_t*		dst;
		size_t			cap;		// including the terminator; 0 = count only
		size_t			len;
		bool			truncated;
		std::u16string*	grow;		// when set, append here instead

		void Put( char16_t c )
		{
			if ( grow ) { grow->push_back( c ); ++len; return; }
			if ( cap && len + 1 < cap ) dst[len] = c;
			else truncated = true;
			++len;
		}
		void Put( const char16_t* s, size_t n )	{ for ( size_t i = 0; i < n; ++i ) Put( s[i] ); }
		void PutAscii( const char* s )			{ for ( ; *s; ++s ) Put( (char16_t)(unsigned char)*s ); }
		void Finish()
		{
			if ( grow || !cap ) return;
			dst[len < cap ? len : cap - 1] = 0;
		}
	};

	void PutPadded( sWideOut& o, const char16_t* s, size_t n, int width, bool left )
	{
		size_t pad = width > 0 && (size_t)width > n ? (size_t)width - n : 0;
		if ( !left ) for ( size_t i = 0; i < pad; ++i ) o.Put( u' ' );
		o.Put( s, n );
		if ( left ) for ( size_t i = 0; i < pad; ++i ) o.Put( u' ' );
	}

	void FormatWide( sWideOut& o, const char16_t* fmt, va_list args )
	{
		static const char16_t kNull[] = u"(null)";
		for ( const char16_t* p = fmt; *p; ++p )
		{
			if ( *p != u'%' ) { o.Put( *p ); continue; }
			const char16_t* start = p++;
			if ( *p == u'%' ) { o.Put( u'%' ); continue; }

			std::string spec = "%";
			bool left = false;
			while ( *p == u'-' || *p == u'+' || *p == u' ' || *p == u'#' || *p == u'0' )
			{
				if ( *p == u'-' ) left = true;
				spec += (char)*p++;
			}
			int width = -1;
			if ( *p == u'*' ) { width = va_arg( args, int ); if ( width < 0 ) { left = true; width = -width; spec += '-'; } spec += std::to_string( width ); ++p; }
			else if ( *p >= u'0' && *p <= u'9' ) { width = 0; while ( *p >= u'0' && *p <= u'9' ) { width = width * 10 + ( *p - u'0' ); spec += (char)*p++; } }
			int precision = -1;
			if ( *p == u'.' )
			{
				++p;
				precision = 0;
				if ( *p == u'*' ) { precision = va_arg( args, int ); ++p; }
				else while ( *p >= u'0' && *p <= u'9' ) precision = precision * 10 + ( *p++ - u'0' );
				if ( precision >= 0 ) spec += "." + std::to_string( precision );
			}

			// Length modifiers (MSVC adds I, I32, I64, w)
			enum { LEN_NONE, LEN_HH, LEN_H, LEN_L, LEN_LL, LEN_BIGL, LEN_Z, LEN_J, LEN_T, LEN_W } len = LEN_NONE;
			if ( *p == u'h' ) { ++p; len = LEN_H; if ( *p == u'h' ) { ++p; len = LEN_HH; } }
			else if ( *p == u'l' ) { ++p; len = LEN_L; if ( *p == u'l' ) { ++p; len = LEN_LL; } }
			else if ( *p == u'L' ) { ++p; len = LEN_BIGL; }
			else if ( *p == u'z' ) { ++p; len = LEN_Z; }
			else if ( *p == u'j' ) { ++p; len = LEN_J; }
			else if ( *p == u't' ) { ++p; len = LEN_T; }
			else if ( *p == u'w' ) { ++p; len = LEN_W; }
			else if ( *p == u'I' )
			{
				if ( p[1] == u'6' && p[2] == u'4' ) { p += 3; len = LEN_LL; }
				else if ( p[1] == u'3' && p[2] == u'2' ) { p += 3; len = LEN_NONE; }
				else { ++p; len = LEN_Z; }
			}

			char16_t conv = *p;
			char tmp[512];
			switch ( conv )
			{
			case u'd': case u'i':
				{
					long long v;
					switch ( len )
					{
					case LEN_HH: v = (signed char)va_arg( args, int ); break;
					case LEN_H:  v = (short)va_arg( args, int ); break;
					case LEN_L:  v = va_arg( args, long ); break;
					case LEN_LL: v = va_arg( args, long long ); break;
					case LEN_Z: case LEN_T: v = (long long)va_arg( args, ssize_t ); break;
					case LEN_J:  v = (long long)va_arg( args, intmax_t ); break;
					default:     v = va_arg( args, int ); break;
					}
					snprintf( tmp, sizeof( tmp ), ( spec + "lld" ).c_str(), v );
					o.PutAscii( tmp );
				}
				break;
			case u'u': case u'o': case u'x': case u'X':
				{
					unsigned long long v;
					switch ( len )
					{
					case LEN_HH: v = (unsigned char)va_arg( args, unsigned int ); break;
					case LEN_H:  v = (unsigned short)va_arg( args, unsigned int ); break;
					case LEN_L:  v = va_arg( args, unsigned long ); break;
					case LEN_LL: v = va_arg( args, unsigned long long ); break;
					case LEN_Z: case LEN_T: v = (unsigned long long)va_arg( args, size_t ); break;
					case LEN_J:  v = (unsigned long long)va_arg( args, uintmax_t ); break;
					default:     v = va_arg( args, unsigned int ); break;
					}
					snprintf( tmp, sizeof( tmp ), ( spec + "ll" + (char)conv ).c_str(), v );
					o.PutAscii( tmp );
				}
				break;
			case u'f': case u'F': case u'e': case u'E': case u'g': case u'G': case u'a': case u'A':
				if ( len == LEN_BIGL ) snprintf( tmp, sizeof( tmp ), ( spec + "L" + (char)conv ).c_str(), va_arg( args, long double ) );
				else snprintf( tmp, sizeof( tmp ), ( spec + (char)conv ).c_str(), va_arg( args, double ) );
				o.PutAscii( tmp );
				break;
			case u'p':
				snprintf( tmp, sizeof( tmp ), "%016llX", (unsigned long long)(uintptr_t)va_arg( args, void* ) );	// MSVC prints fixed-width hex
				PutPadded( o, NtlUtf8ToUtf16( tmp ).c_str(), strlen( tmp ), width, left );
				break;
			case u'c': case u'C':
				{
					int v = va_arg( args, int );
					bool narrow = ( conv == u'C' && len != LEN_L && len != LEN_W ) || ( conv == u'c' && len == LEN_H );
					char16_t ch = narrow ? (char16_t)(unsigned char)v : (char16_t)v;
					PutPadded( o, &ch, 1, width, left );
				}
				break;
			case u's': case u'S': case u'Z':
				{
					bool narrow = ( conv == u'S' && len != LEN_L && len != LEN_W ) || ( conv == u's' && len == LEN_H );
					if ( narrow )
					{
						const char* s = va_arg( args, const char* );
						std::u16string w = s ? NtlUtf8ToUtf16( s ) : std::u16string( kNull );
						size_t n = precision >= 0 && (size_t)precision < w.size() ? (size_t)precision : w.size();
						PutPadded( o, w.c_str(), n, width, left );
					}
					else
					{
						const char16_t* s = va_arg( args, const char16_t* );
						if ( !s ) s = kNull;
						size_t n = precision >= 0 ? wcsnlen( s, (size_t)precision ) : wcslen( s );
						PutPadded( o, s, n, width, left );
					}
				}
				break;
			case u'n':
				{
					int* pn = va_arg( args, int* );
					if ( pn ) *pn = (int)o.len;
				}
				break;
			default:
				// Unknown conversion: print it as is (MSVC would raise the invalid parameter handler)
				o.Put( start, (size_t)( p - start ) + ( *p ? 1 : 0 ) );
				if ( !*p ) return;
				break;
			}
		}
	}
}

int NtlVswprintf( char16_t* dst, size_t size, const char16_t* fmt, va_list args )
{
	if ( !fmt || ( size && !dst ) ) return -1;
	sWideOut o = { dst, size, 0, false, NULL };
	va_list copy;
	va_copy( copy, args );
	FormatWide( o, fmt, copy );
	va_end( copy );
	o.Finish();
	return o.truncated ? -1 : (int)o.len;
}

int vswprintf( char16_t* dst, size_t size, const char16_t* fmt, va_list args )	{ return NtlVswprintf( dst, size, fmt, args ); }
int swprintf( char16_t* dst, size_t size, const char16_t* fmt, ... )				{ va_list a; va_start( a, fmt ); int n = NtlVswprintf( dst, size, fmt, a ); va_end( a ); return n; }
int swprintf( char16_t* dst, const char16_t* fmt, ... )							{ va_list a; va_start( a, fmt ); int n = NtlVswprintf( dst, (size_t)INT_MAX, fmt, a ); va_end( a ); return n; }
int wsprintfW( char16_t* dst, const char16_t* fmt, ... )							{ va_list a; va_start( a, fmt ); int n = NtlVswprintf( dst, 1024, fmt, a ); va_end( a ); return n; }	// Win32 limit: 1024 chars

int vswprintf_s( char16_t* dst, size_t size, const char16_t* fmt, va_list args )
{
	if ( !dst || size == 0 || !fmt ) { WideInvalidParameter( "vswprintf_s" ); return -1; }
	int n = NtlVswprintf( dst, size, fmt, args );
	if ( n < 0 ) { dst[0] = 0; WideInvalidParameter( "vswprintf_s" ); }
	return n;
}

int _vscwprintf( const char16_t* fmt, va_list args )
{
	if ( !fmt ) return -1;
	std::u16string buf( 256, u'\0' );
	for ( ;; )
	{
		va_list copy;
		va_copy( copy, args );
		int n = NtlVswprintf( &buf[0], buf.size(), fmt, copy );
		va_end( copy );
		if ( n >= 0 ) return n;
		if ( buf.size() > ( 64u << 20 ) ) return -1;
		buf.resize( buf.size() * 4 );
	}
}

int swprintf_s( char16_t* dst, size_t size, const char16_t* fmt, ... )			{ va_list a; va_start( a, fmt ); int n = vswprintf_s( dst, size, fmt, a ); va_end( a ); return n; }

int _vsnwprintf_s( char16_t* dst, size_t size, size_t count, const char16_t* fmt, va_list args )
{
	if ( !dst || size == 0 || !fmt ) { WideInvalidParameter( "_vsnwprintf_s" ); return -1; }
	size_t limit = ( count == _TRUNCATE || count >= size ) ? size : count + 1;
	int n = NtlVswprintf( dst, limit, fmt, args );
	if ( n < 0 && !( count == _TRUNCATE || count < size ) ) { dst[0] = 0; WideInvalidParameter( "_vsnwprintf_s" ); }
	return n;
}

int _snwprintf_s( char16_t* dst, size_t size, size_t count, const char16_t* fmt, ... ) { va_list a; va_start( a, fmt ); int n = _vsnwprintf_s( dst, size, count, fmt, a ); va_end( a ); return n; }

// MSVC _snwprintf: no terminator when the output fills the buffer exactly; -1 when truncated.
int _vsnwprintf( char16_t* dst, size_t count, const char16_t* fmt, va_list args )
{
	std::u16string tmp;
	sWideOut o = { NULL, 0, 0, false, &tmp };
	va_list copy;
	va_copy( copy, args );
	FormatWide( o, fmt, copy );
	va_end( copy );
	size_t n = tmp.size() < count ? tmp.size() : count;
	if ( n ) memcpy( dst, tmp.data(), n * sizeof( char16_t ) );
	if ( tmp.size() < count ) dst[tmp.size()] = 0;
	return tmp.size() > count ? -1 : (int)tmp.size();
}

int _snwprintf( char16_t* dst, size_t count, const char16_t* fmt, ... ) { va_list a; va_start( a, fmt ); int n = _vsnwprintf( dst, count, fmt, a ); va_end( a ); return n; }

int NtlWprintf( FILE* f, const char16_t* fmt, ... )
{
	std::u16string tmp;
	sWideOut o = { NULL, 0, 0, false, &tmp };
	va_list a;
	va_start( a, fmt );
	FormatWide( o, fmt, a );
	va_end( a );
	std::string u8 = NtlUtf16ToUtf8( tmp.c_str(), tmp.size() );
	fwrite( u8.data(), 1, u8.size(), f );
	return (int)tmp.size();
}

FILE* _wfopen( const char16_t* name, const char16_t* mode )
{
	FILE* f = NULL;
	_wfopen_s( &f, name, mode );
	return f;
}

errno_t _wfopen_s( FILE** ppFile, const char16_t* name, const char16_t* mode )
{
	if ( !ppFile || !name || !mode ) return EINVAL;
	return fopen_s( ppFile, NtlUtf16ToUtf8( name ).c_str(), NtlUtf16ToUtf8( mode ).c_str() );
}

// ---- BSTR: like Windows, a 4-byte byte-length prefix precedes the characters and a NUL follows ----
BSTR SysAllocStringLen( const OLECHAR* pch, UINT cch )
{
	uint32_t* block = (uint32_t*)malloc( sizeof( uint32_t ) + ( (size_t)cch + 1 ) * sizeof( OLECHAR ) );
	if ( !block ) return NULL;
	block[0] = (uint32_t)( cch * sizeof( OLECHAR ) );
	BSTR str = (BSTR)( block + 1 );
	if ( pch ) memcpy( str, pch, (size_t)cch * sizeof( OLECHAR ) );
	else memset( str, 0, (size_t)cch * sizeof( OLECHAR ) );
	str[cch] = 0;
	return str;
}

BSTR SysAllocString( const OLECHAR* psz )
{
	return psz ? SysAllocStringLen( psz, (UINT)wcslen( psz ) ) : NULL;
}

void SysFreeString( BSTR bstr )
{
	if ( bstr ) free( (uint32_t*)bstr - 1 );
}

UINT SysStringLen( BSTR bstr )
{
	return bstr ? ( (uint32_t*)bstr )[-1] / sizeof( OLECHAR ) : 0;
}

int MessageBoxW( HWND hWnd, LPCWSTR text, LPCWSTR caption, UINT type )
{
	return MessageBoxA( hWnd, text ? NtlUtf16ToUtf8( text ).c_str() : NULL, caption ? NtlUtf16ToUtf8( caption ).c_str() : NULL, type );
}

#endif // !_WIN32
