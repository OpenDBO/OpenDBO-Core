//***********************************************************************************
//
//	File		:	NtlMiniDump.h
//
//	Begin		:	2007-03-05
//
//	Copyright	:	¨Ï NTL-Inc Co., Ltd
//
//	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
//
//	Desc		:	
//
//***********************************************************************************

#pragma once


class CNtlMiniDump
{
public:

	CNtlMiniDump(void);

	virtual ~CNtlMiniDump(void);


public:

	static bool			Start();

	static void			Stop();

	static void			Snapshot();

	//static void			ThreadSnapshot(void *hThread, SYSTEMTIME *SystemTime, bool bIsDump);


public:

	static int			UnitTest();

	static void			SetDumpPath( const char * lptFilePath );
	static char*		GetDumpPath() { return m_szDumpPath; }

#if !defined(_WIN32)
	// Linux: crash handling is signals + a text report (backtrace, registers, memory map) + core dump.
	// Per-thread alternate signal stack so a stack overflow is reported too. CNtlThread calls these;
	// Start() prepares the calling thread.
	static void			PrepareThread();
	static void			ReleaseThread();
	// Path of the last report written (crash or Snapshot), empty if none.
	static const char*	GetLastReportPath();
#endif
private:

	static char			m_szDumpPath[MAX_PATH + 1];
};
