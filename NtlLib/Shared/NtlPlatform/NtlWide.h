//*****************************************************************************
// NtlWide.h - UTF-16 text that is identical on Windows and Linux
//
// The protocol and the binary tables store text as UTF-16 (WCHAR, 2 bytes).
// On Windows WCHAR is wchar_t; on Linux wchar_t is 4 bytes, so WCHAR is
// char16_t and this header provides the wide CRT functions the server uses for
// char16_t, with MSVC semantics (in wide printf, %s is a wide string).
//
// Portable spelling for new or rewritten code (works on both platforms):
//   NTL_W("text")      instead of L"text"
//   NtlWString         instead of std::wstring
//
// Phase L2 rewrites existing L"..." / std::wstring with a script.
//*****************************************************************************
#ifndef _NTL_WIDE_H_
#define _NTL_WIDE_H_

#include <string>

#if defined(_WIN32)

#	define NTL_W(s)		L##s
typedef std::wstring	NtlWString;
typedef wchar_t			WCHAR;		// same typedef as winnt.h (a repeated identical typedef is valid C++)
inline NtlWString NtlToWString( long long v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( unsigned long long v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( int v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( unsigned int v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( long v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( unsigned long v ) { return std::to_wstring( v ); }
inline NtlWString NtlToWString( double v ) { return std::to_wstring( v ); }

#else

#	define NTL_W(s)		u##s
typedef std::u16string	NtlWString;
template <typename T> inline NtlWString NtlToWString( T v )
{
	std::string n = std::to_string( v );
	return NtlWString( n.begin(), n.end() );	// digits, sign, dot: ASCII
}

#include <stdarg.h>
#include <stddef.h>
#include <stdint.h>

// Conversions (code pages via iconv; CP_ACP comes from DBO_ACP, default 1252)
#define CP_ACP					0
#define CP_OEMCP				1
#define CP_THREAD_ACP			3
#define CP_UTF7					65000
#define CP_UTF8					65001
#define MB_PRECOMPOSED			0x00000001
#define MB_ERR_INVALID_CHARS	0x00000008
#define WC_NO_BEST_FIT_CHARS	0x00000400

UINT	GetACP( void );
UINT	GetOEMCP( void );
int		MultiByteToWideChar( UINT codePage, DWORD flags, const char* src, int srcLen, char16_t* dst, int dstLen );
int		WideCharToMultiByte( UINT codePage, DWORD flags, const char16_t* src, int srcLen, char* dst, int dstLen, const char* defaultChar, BOOL* usedDefault );

// UTF helpers usable anywhere on Linux
std::string		NtlUtf16ToUtf8( const char16_t* s, size_t len = (size_t)-1 );
std::u16string	NtlUtf8ToUtf16( const char* s, size_t len = (size_t)-1 );

// String functions (char16_t overloads; glibc's wchar_t versions stay untouched)
size_t		wcslen( const char16_t* s );
size_t		wcsnlen( const char16_t* s, size_t maxCount );
size_t		wcsnlen_s( const char16_t* s, size_t maxCount );
int			wcscmp( const char16_t* a, const char16_t* b );
int			wcsncmp( const char16_t* a, const char16_t* b, size_t n );
int			_wcsicmp( const char16_t* a, const char16_t* b );
int			_wcsnicmp( const char16_t* a, const char16_t* b, size_t n );
char16_t*	wcscpy( char16_t* dst, const char16_t* src );
char16_t*	wcsncpy( char16_t* dst, const char16_t* src, size_t n );
char16_t*	wcscat( char16_t* dst, const char16_t* src );
const char16_t*	wcschr( const char16_t* s, char16_t c );
char16_t*		wcschr( char16_t* s, char16_t c );
const char16_t*	wcsrchr( const char16_t* s, char16_t c );
char16_t*		wcsrchr( char16_t* s, char16_t c );
const char16_t*	wcsstr( const char16_t* s, const char16_t* sub );
char16_t*		wcsstr( char16_t* s, const char16_t* sub );
char16_t*	_wcslwr( char16_t* s );
char16_t*	_wcsupr( char16_t* s );
char16_t*	wmemcpy( char16_t* dst, const char16_t* src, size_t n );
char16_t*	wmemmove( char16_t* dst, const char16_t* src, size_t n );
char16_t*	wmemset( char16_t* dst, char16_t c, size_t n );
int			wmemcmp( const char16_t* a, const char16_t* b, size_t n );

errno_t		wcscpy_s( char16_t* dst, size_t size, const char16_t* src );
errno_t		wcsncpy_s( char16_t* dst, size_t size, const char16_t* src, size_t count );
errno_t		wcscat_s( char16_t* dst, size_t size, const char16_t* src );
errno_t		wcsncat_s( char16_t* dst, size_t size, const char16_t* src, size_t count );
errno_t		_wcslwr_s( char16_t* s, size_t size );
errno_t		_wcsupr_s( char16_t* s, size_t size );

int			_wtoi( const char16_t* s );
long		_wtol( const char16_t* s );
long long	_wtoi64( const char16_t* s );
double		_wtof( const char16_t* s );
long		wcstol( const char16_t* s, char16_t** end, int base );
unsigned long	wcstoul( const char16_t* s, char16_t** end, int base );
long long	wcstoll( const char16_t* s, char16_t** end, int base );
double		wcstod( const char16_t* s, char16_t** end );
char16_t*	_itow( int value, char16_t* buf, int radix );
char16_t*	_i64tow( long long value, char16_t* buf, int radix );
errno_t		_itow_s( int value, char16_t* buf, size_t size, int radix );

char16_t	towlower( char16_t c );
char16_t	towupper( char16_t c );
int			iswspace( char16_t c );
int			iswdigit( char16_t c );
int			iswalpha( char16_t c );
int			iswalnum( char16_t c );

// Formatting, MSVC wide semantics: %s/%ls = char16_t*, %S/%hs = char*, %c = char16_t, %C/%hc = char.
// Returns the number of char16_t written (without the terminator), -1 on error/truncation.
int			NtlVswprintf( char16_t* dst, size_t size, const char16_t* fmt, va_list args );
int			vswprintf( char16_t* dst, size_t size, const char16_t* fmt, va_list args );
int			swprintf( char16_t* dst, size_t size, const char16_t* fmt, ... );
int			swprintf( char16_t* dst, const char16_t* fmt, ... );		// MSVC legacy form (unbounded)
int			vswprintf_s( char16_t* dst, size_t size, const char16_t* fmt, va_list args );
int			_vscwprintf( const char16_t* fmt, va_list args );	// length without the terminator
int			swprintf_s( char16_t* dst, size_t size, const char16_t* fmt, ... );
int			_vsnwprintf_s( char16_t* dst, size_t size, size_t count, const char16_t* fmt, va_list args );
int			_snwprintf_s( char16_t* dst, size_t size, size_t count, const char16_t* fmt, ... );
int			_vsnwprintf( char16_t* dst, size_t count, const char16_t* fmt, va_list args );
int			_snwprintf( char16_t* dst, size_t count, const char16_t* fmt, ... );
int			wsprintfW( char16_t* dst, const char16_t* fmt, ... );
int			NtlWprintf( FILE* f, const char16_t* fmt, ... );				// prints UTF-8
#define		wprintf( ... )			NtlWprintf( stdout, __VA_ARGS__ )
#define		fwprintf( f, ... )		NtlWprintf( f, __VA_ARGS__ )

FILE*		_wfopen( const char16_t* name, const char16_t* mode );
errno_t		_wfopen_s( FILE** ppFile, const char16_t* name, const char16_t* mode );

// Array overloads (MSVC deduces the buffer size)
template <size_t N> inline errno_t wcscpy_s( char16_t (&dst)[N], const char16_t* src )					{ return wcscpy_s( dst, N, src ); }
template <size_t N> inline errno_t wcsncpy_s( char16_t (&dst)[N], const char16_t* src, size_t count )	{ return wcsncpy_s( dst, N, src, count ); }
template <size_t N> inline errno_t wcscat_s( char16_t (&dst)[N], const char16_t* src )					{ return wcscat_s( dst, N, src ); }
template <size_t N> inline errno_t wcsncat_s( char16_t (&dst)[N], const char16_t* src, size_t count )	{ return wcsncat_s( dst, N, src, count ); }
template <size_t N> inline errno_t _wcslwr_s( char16_t (&s)[N] )										{ return _wcslwr_s( s, N ); }
template <size_t N> inline errno_t _itow_s( int value, char16_t (&buf)[N], int radix )					{ return _itow_s( value, buf, N, radix ); }
template <size_t N> inline int vswprintf_s( char16_t (&dst)[N], const char16_t* fmt, va_list args )		{ return vswprintf_s( dst, N, fmt, args ); }
template <size_t N, typename... A> inline int swprintf_s( char16_t (&dst)[N], const char16_t* fmt, A... args )	{ return swprintf_s( dst, N, fmt, args... ); }
template <size_t N, typename... A> inline int swprintf( char16_t (&dst)[N], const char16_t* fmt, A... args )		{ return swprintf( dst, N, fmt, args... ); }
template <size_t N, typename... A> inline int _snwprintf_s( char16_t (&dst)[N], size_t count, const char16_t* fmt, A... args ) { return _snwprintf_s( dst, N, count, fmt, args... ); }

#endif // !_WIN32

#endif // _NTL_WIDE_H_
