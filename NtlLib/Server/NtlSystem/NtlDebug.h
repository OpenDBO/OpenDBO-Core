//***********************************************************************************
//
//	File		:	NtlDebug.h
//
//	Begin		:	2005-12-06
//
//	Copyright	:	ⓒ NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	각종 디버그 관련 유틸리티
//
//***********************************************************************************

#pragma once


#include "NtlMiniDump.h"

#include <crtdbg.h>
#include <stdio.h>


#define __NTL_DEBUG_PRINT__


//-----------------------------------------------------------------------------------
// static variable
//-----------------------------------------------------------------------------------
extern const unsigned int PRINT_BUF_SIZE;
extern unsigned int s_dwCurFlag;
extern FILE * s_curStream;
//-----------------------------------------------------------------------------------



#ifdef __NTL_DEBUG_PRINT__

	void NtlSetPrintStream(FILE * fp);
	void NtlSetPrintFlag(unsigned int dwFlag);
	void NtlDebugPrint(unsigned int dwFlag, LPCTSTR lpszText, ...);

	// shows or forgets the command prompt, so that messages are printed above it. Only a real console gets one.
	void NtlShowPrompt(bool bShow);

	#define NTL_PRINT			NtlDebugPrint

#else


	inline void NtlSetPrintStream(FILE * fp) {}
	inline void NtlSetPrintFlag(unsigned int dwFlag) {}
	inline void NtlDebugPrint(unsigned int dwFlag, LPCTSTR lpszText, ...) {}
	inline void NtlShowPrompt(bool bShow) {}

	#define NTL_PRINT			1 ? (void) 0 : NtlDebugPrint


#endif


#if defined( _DEBUG ) && defined( _DEVEL )

	#define NTL_DBGREPORT(msg, ...)																	\
	{																								\
		if( 1 == _CrtDbgReport( _CRT_ASSERT, __FILE__, __LINE__, __FUNCTION__, msg, __VA_ARGS__ ) ) \
			_CrtDbgBreak();																			\
	}

	#define NTL_ASSERT(x)			_ASSERT(x)

#elif defined( _DEBUG )

	#define NTL_DBGREPORT(msg, ...)

	#define NTL_ASSERT(x)																			\
			(void) ( (!!(x)) ||																		\
					(CNtlMiniDump::Snapshot(), 0))

#else

	#define NTL_DBGREPORT(msg, ...)

	#define NTL_ASSERT(x)																			\
			(void) ( (!!(x)) ||																		\
					(CNtlMiniDump::Snapshot(), 0))

#endif


#define PRINT_SYSTEM		0x01

// kinds of message, each with its own label and color. They contain the PRINT_SYSTEM bit, so NtlSetPrintFlag
// lets them through like any other message.
#define PRINT_OK			0x0101
#define PRINT_WARNING		0x0201
#define PRINT_ERROR			0x0401
#define PRINT_TITLE			0x0801

#define PRINT_ALL			0xFFFFFFFF
