//*****************************************************************************
// net_test_stubs.cpp  (Linux L3 tests only)
//
// Weak stand-ins for NtlSystem functions whose translation units do not
// compile on Linux yet (NtlDebug.cpp, NtlError.cpp, NtlLog.cpp ... belong to
// other port tasks). Weak: as soon as the real object files build, they win.
//*****************************************************************************
#include "NtlBase.h"
#include "NtlDebug.h"
#include "NtlError.h"
#include "NtlString.h"
#include "NtlLog.h"

#include <stdarg.h>

#define NTL_TEST_WEAK __attribute__((weak))

NTL_TEST_WEAK void NtlDebugPrint( unsigned int dwFlag, LPCTSTR lpszText, ... )
{
	(void)dwFlag;
	if( NULL == getenv( "NET_TEST_VERBOSE" ) )
		return;
	va_list args;
	va_start( args, lpszText );
	vfprintf( stderr, lpszText, args );
	va_end( args );
	fputc( '\n', stderr );
}

NTL_TEST_WEAK const char * NtlGetErrorMessage( int iErrorCode )
{
	static thread_local char buf[64];
	snprintf( buf, sizeof( buf ), "error %d", iErrorCode );
	return buf;
}

NTL_TEST_WEAK void NtlGetErrorString( CNtlString & rStrError, int iErrorCode )
{
	rStrError = NtlGetErrorMessage( iErrorCode );
}

// NtlLog.cpp does not build on Linux yet (Utils.cpp references the log macros)
NTL_TEST_WEAK bool CNtlLog::IsNew( LPCTSTR lpszFile, int nLine, LPCTSTR lpszFunc )
{
	(void)lpszFile; (void)nLine; (void)lpszFunc;
	return false;
}
