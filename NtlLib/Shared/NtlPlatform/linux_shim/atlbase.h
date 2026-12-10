// Linux stand-in for <atlbase.h>: the server's Win32 surface comes from NtlPlatform.
// See NtlLib/Shared/NtlPlatform/NtlPlatform.h.
#pragma once
#include "../NtlPlatform.h"

#ifdef __cplusplus
#include <string>

// ATL string conversion macros (USES_CONVERSION + W2A/A2W). The converted string is a
// temporary that lives until the end of the full expression, which is how the code uses
// them (as call arguments); ATL's alloca buffers live longer, so never keep the pointer.
class CNtlAtlW2A
{
public:
	explicit CNtlAtlW2A( const WCHAR* w ) : m_bNull( w == NULL )
	{
		if ( m_bNull ) return;
		int n = WideCharToMultiByte( CP_ACP, 0, w, -1, NULL, 0, NULL, NULL );
		m_str.assign( n > 0 ? (size_t)n : 1, '\0' );
		if ( n > 0 ) WideCharToMultiByte( CP_ACP, 0, w, -1, &m_str[0], n, NULL, NULL );
	}
	operator char*()		{ return m_bNull ? NULL : &m_str[0]; }
private:
	std::string	m_str;
	bool		m_bNull;
};

class CNtlAtlA2W
{
public:
	explicit CNtlAtlA2W( const char* a ) : m_bNull( a == NULL )
	{
		if ( m_bNull ) return;
		int n = MultiByteToWideChar( CP_ACP, 0, a, -1, NULL, 0 );
		m_str.assign( n > 0 ? (size_t)n : 1, u'\0' );
		if ( n > 0 ) MultiByteToWideChar( CP_ACP, 0, a, -1, &m_str[0], n );
	}
	operator WCHAR*()		{ return m_bNull ? NULL : &m_str[0]; }
private:
	std::u16string	m_str;
	bool			m_bNull;
};

#define USES_CONVERSION		((void)0)
#define W2A( w )			( (char*)CNtlAtlW2A( w ) )
#define W2CA( w )			( (const char*)(char*)CNtlAtlW2A( w ) )
#define A2W( a )			( (WCHAR*)CNtlAtlA2W( a ) )
#define A2CW( a )			( (const WCHAR*)(WCHAR*)CNtlAtlA2W( a ) )
#endif // __cplusplus
