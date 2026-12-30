//***********************************************************************************
//
//	File		:	NtlDebug.cpp
//
//	Begin		:	2005-12-06
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	디버그 관련 유틸리티
//
//***********************************************************************************

#include "stdafx.h"
#include "NtlDebug.h"
#include "NtlMutex.h"


#ifdef __NTL_DEBUG_PRINT__

#include <stdarg.h>
#include <string.h>
#include <tchar.h>

#include <mutex>
#include <string>

#if defined(_WIN32)
	#ifndef ENABLE_VIRTUAL_TERMINAL_PROCESSING
		#define ENABLE_VIRTUAL_TERMINAL_PROCESSING	0x0004
	#endif
#else
	#include <unistd.h>
#endif


//-----------------------------------------------------------------------------------
// static variable
//-----------------------------------------------------------------------------------
const unsigned int PRINT_BUF_SIZE	= 2048;
unsigned int s_dwCurFlag				= 0xFFFFFFFF;
FILE * s_curStream					= stderr;
//-----------------------------------------------------------------------------------


namespace
{
	constexpr const char* COLOR_RESET	= "\x1b[0m";
	constexpr const char* COLOR_TIME	= "\x1b[90m";
	constexpr const char* COLOR_TAG		= "\x1b[96m";
	constexpr const char* ERASE_LINE	= "\r\x1b[2K";

	constexpr const char* PROMPT		= "Cmd > ";

	// a "[Navigator]" like word at the start of a message is only taken as a tag up to this length
	constexpr size_t MAX_TAG_LENGTH	= 24;

	// true while the prompt is the last thing on the screen. Guarded by GetPrintMutex
	bool s_bPromptVisible			= false;

	struct sPRINT_STYLE
	{
		const char*		pszLabel;
		const char*		pszLabelColor;
		const char*		pszTextColor;
	};

	const sPRINT_STYLE& GetPrintStyle(unsigned int dwFlag)
	{
		static const sPRINT_STYLE info		= { "INFO ", "\x1b[37m",		"" };
		static const sPRINT_STYLE ok		= { "OK   ", "\x1b[1;92m",	"" };
		static const sPRINT_STYLE warning	= { "WARN ", "\x1b[1;93m",	"\x1b[93m" };
		static const sPRINT_STYLE error		= { "ERROR", "\x1b[1;91m",	"\x1b[91m" };
		static const sPRINT_STYLE title		= { "     ", "",			"\x1b[1;38;5;214m" };

		if( (dwFlag & PRINT_ERROR) == PRINT_ERROR )			return error;
		if( (dwFlag & PRINT_WARNING) == PRINT_WARNING )		return warning;
		if( (dwFlag & PRINT_OK) == PRINT_OK )				return ok;
		if( (dwFlag & PRINT_TITLE) == PRINT_TITLE )			return title;

		return info;
	}

	// one message at a time, whichever thread it comes from
	std::mutex& GetPrintMutex()
	{
		static std::mutex s_mutex;
		return s_mutex;
	}

	// false when the output goes to a file, a pipe or `docker logs`: those get plain text
	bool IsColorConsole()
	{
#if defined(_WIN32)
		static const bool s_bColor = []()
		{
			const HANDLE hConsole = ::GetStdHandle( STD_ERROR_HANDLE );
			DWORD dwMode = 0;
			return ::GetConsoleMode( hConsole, &dwMode )
				&& ::SetConsoleMode( hConsole, dwMode | ENABLE_PROCESSED_OUTPUT | ENABLE_VIRTUAL_TERMINAL_PROCESSING );
		}();
#else
		static const bool s_bColor = isatty( STDERR_FILENO ) != 0;
#endif
		return s_bColor;
	}

	// what has to be printed first so that the message starts on a line of its own.
	// The prompt is replaced by the message, unless a command is being typed after it.
	const char* PrepareLine()
	{
#if defined(_WIN32)
		CONSOLE_SCREEN_BUFFER_INFO info;
		if( ::GetConsoleScreenBufferInfo( ::GetStdHandle( STD_ERROR_HANDLE ), &info ) )
		{
			const int nColumn = info.dwCursorPosition.X;
			if( s_bPromptVisible && nColumn != static_cast<int>( strlen( PROMPT ) ) )
				s_bPromptVisible = false;

			if( !s_bPromptVisible )
				return nColumn > 0 ? "\n" : "";
		}
#endif
		return s_bPromptVisible ? ERASE_LINE : "";
	}

	// the text can hold names chosen by players: a control character must not reach the console, where it could be
	// a command, and a line break must not look like another message
	std::string CleanText(const char* lpszText)
	{
		std::string strText( lpszText );

		for( char& ch : strText )
		{
			if( static_cast<unsigned char>( ch ) < 0x20 || ch == 0x7f )
				ch = ' ';
		}

		strText.erase( strText.find_last_not_of( ' ' ) + 1 );
		return strText;
	}

	std::string FormatColored(const sPRINT_STYLE& rStyle, const SYSTEMTIME& rTime, const std::string& rText)
	{
		char szTime[32];
		sprintf_s( szTime, sizeof( szTime ), "%02d:%02d:%02d", rTime.wHour, rTime.wMinute, rTime.wSecond );

		std::string strLine = std::string( COLOR_TIME ) + szTime + COLOR_RESET + "  "
			+ rStyle.pszLabelColor + rStyle.pszLabel + COLOR_RESET + "  ";

		size_t nTagLength = 0;
		if( !rText.empty() && rText[0] == '[' )
		{
			const size_t nEnd = rText.find( ']' );
			if( nEnd != std::string::npos && nEnd < MAX_TAG_LENGTH )
				nTagLength = nEnd + 1;
		}

		if( nTagLength > 0 )
			strLine += COLOR_TAG + rText.substr( 0, nTagLength ) + COLOR_RESET;

		return strLine + rStyle.pszTextColor + rText.substr( nTagLength ) + COLOR_RESET + "\n";
	}

	std::string FormatPlain(const sPRINT_STYLE& rStyle, const SYSTEMTIME& rTime, const std::string& rText)
	{
		char szTime[64];
		sprintf_s( szTime, sizeof( szTime ), "[%d-%02d-%02d %02d:%02d:%02d.%03d]", rTime.wYear, rTime.wMonth, rTime.wDay,
			rTime.wHour, rTime.wMinute, rTime.wSecond, rTime.wMilliseconds );

		return std::string( szTime ) + " " + rStyle.pszLabel + " " + rText + "\n";
	}

	void Write(FILE* fp, const std::string& rText)
	{
		fwrite( rText.data(), 1, rText.size(), fp );
		fflush( fp );
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void NtlSetPrintStream(FILE * fp)
{
	s_curStream = fp;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void NtlSetPrintFlag(unsigned int dwFlag)
{
	s_dwCurFlag = dwFlag;
}

//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void NtlDebugPrint(unsigned int dwFlag, LPCTSTR lpszText, ...)
{
	if( dwFlag & s_dwCurFlag )
	{
		char szBuffer[PRINT_BUF_SIZE + 1] = { 0x00, };

		va_list args;
		va_start( args, lpszText );
		_vsnprintf_s( szBuffer, _TRUNCATE, lpszText, args );
		va_end( args );

		const std::string strText = CleanText( szBuffer );
		const sPRINT_STYLE& rStyle = GetPrintStyle( dwFlag );

		SYSTEMTIME systemTime;
		GetLocalTime( &systemTime );

		const bool bColor = IsColorConsole();
		const std::string strLine = bColor ? FormatColored( rStyle, systemTime, strText ) : FormatPlain( rStyle, systemTime, strText );

		std::lock_guard<std::mutex> lock( GetPrintMutex() );

		if( bColor )
		{
			const std::string strStart = PrepareLine();
			Write( stderr, strStart + strLine + (s_bPromptVisible ? PROMPT : "") );
		}
		else
		{
			Write( stderr, strLine );
		}

		if( s_curStream && s_curStream != stderr )
			Write( s_curStream, FormatPlain( rStyle, systemTime, strText ) );
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void NtlShowPrompt(bool bShow)
{
	std::lock_guard<std::mutex> lock( GetPrintMutex() );

	s_bPromptVisible = bShow && IsColorConsole();
	if( s_bPromptVisible )
		Write( stderr, PROMPT );
}


#endif // __NTL_DEBUG_PRINT__
