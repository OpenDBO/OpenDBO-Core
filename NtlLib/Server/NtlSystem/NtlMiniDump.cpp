//***********************************************************************************
//
//	File		:	NtlMiniDump.cpp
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


#include "stdafx.h"
#include "NtlMiniDump.h"

#include "NtlDebug.h"
#if defined(_WIN32)
#include "Dbghelp.h"

#include <stdio.h>
#include <tchar.h>

//-----------------------------------------------------------------------------------
//
//-----------------------------------------------------------------------------------
typedef BOOL (WINAPI *MINIDUMPWRITEDUMP)(HANDLE hProcess,
										 DWORD dwPid,
										 HANDLE hFile, 
										 MINIDUMP_TYPE DumpType,
										 CONST PMINIDUMP_EXCEPTION_INFORMATION ExceptionParam,
										 CONST PMINIDUMP_USER_STREAM_INFORMATION UserStreamParam,
										 CONST PMINIDUMP_CALLBACK_INFORMATION CallbackParam);


LPTOP_LEVEL_EXCEPTION_FILTER s_previousExceptionFilter = NULL;

char CNtlMiniDump::m_szDumpPath[MAX_PATH + 1] = ".";
//-----------------------------------------------------------------------------------


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
LONG WINAPI UnHandledExceptionFilter(struct _EXCEPTION_POINTERS * pExceptionInfo)
{
	HMODULE	hDLL = LoadLibrary( TEXT( "DBGHELP.DLL") );
	if ( NULL == hDLL )
	{
		return EXCEPTION_CONTINUE_SEARCH;
	}


	MINIDUMPWRITEDUMP pfnDump = (MINIDUMPWRITEDUMP) GetProcAddress( hDLL, "MiniDumpWriteDump" );
	if( NULL == pfnDump )
	{
		return EXCEPTION_CONTINUE_SEARCH;
	}


	TCHAR		szDumpPath[MAX_PATH + 1] = { 0x00, };
	SYSTEMTIME	SystemTime;

	GetLocalTime( &SystemTime );
	_stprintf_s( szDumpPath, TEXT("%s\\%04d-%02d-%02d %02d_%02d_%02d.dmp"), CNtlMiniDump::GetDumpPath(), SystemTime.wYear, SystemTime.wMonth, SystemTime.wDay, SystemTime.wHour, SystemTime.wMinute, SystemTime.wSecond );

	HANDLE hFile = CreateFile(	szDumpPath,
								GENERIC_WRITE,
								FILE_SHARE_WRITE,
								NULL,
								CREATE_ALWAYS,
								FILE_ATTRIBUTE_NORMAL,
								NULL);

	if( hFile == INVALID_HANDLE_VALUE )
	{
		return EXCEPTION_CONTINUE_SEARCH;
	}


	_MINIDUMP_EXCEPTION_INFORMATION MiniDumpExceptionInfo;

	MiniDumpExceptionInfo.ThreadId			= GetCurrentThreadId();
	MiniDumpExceptionInfo.ExceptionPointers	= pExceptionInfo;
	MiniDumpExceptionInfo.ClientPointers	= NULL;

	if( FALSE == pfnDump(	GetCurrentProcess(),
							GetCurrentProcessId(), 
							hFile, 
#if defined(_DEBUG)
							MiniDumpWithFullMemory, 
#else
							MiniDumpNormal,
#endif
							&MiniDumpExceptionInfo, 
							NULL, 
							NULL ) )
	{
		CloseHandle( hFile );
		return EXCEPTION_EXECUTE_HANDLER;
	}


	CloseHandle( hFile );

	return EXCEPTION_CONTINUE_SEARCH;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlMiniDump::CNtlMiniDump(void)
{
	Start();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlMiniDump::~CNtlMiniDump(void)
{
	Stop();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
bool CNtlMiniDump::Start()
{
	SetErrorMode( SEM_FAILCRITICALERRORS );

	s_previousExceptionFilter = SetUnhandledExceptionFilter( UnHandledExceptionFilter );

	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::Stop()
{
	SetUnhandledExceptionFilter( s_previousExceptionFilter );
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::Snapshot()
{
	_EXCEPTION_POINTERS exceptionPointers;
	ZeroMemory( &exceptionPointers, sizeof( exceptionPointers ) );

	_EXCEPTION_RECORD exceptionRecord;
	ZeroMemory( &exceptionRecord, sizeof( exceptionRecord ) );

	CONTEXT contextRecord;
	ZeroMemory( &contextRecord, sizeof( contextRecord ) );
	contextRecord.ContextFlags = CONTEXT_ALL;//CONTEXT_FULL | CONTEXT_CONTROL | CONTEXT_DEBUG_REGISTERS | CONTEXT_EXTENDED_REGISTERS | CONTEXT_FLOATING_POINT;


	exceptionPointers.ContextRecord = &contextRecord;
	exceptionPointers.ExceptionRecord = &exceptionRecord;


	// Get Thread Context
	if( FALSE == GetThreadContext( GetCurrentThread(), &contextRecord ) )
	{
		NTL_ASSERT( 0 );
		return;
	}

	// Set Virtual Exception Record
	exceptionRecord.ExceptionCode;
	exceptionRecord.ExceptionFlags;
	exceptionRecord.ExceptionRecord;
#if defined(_AMD64_)
	exceptionRecord.ExceptionAddress = (PVOID) contextRecord.Rip;
#else
	exceptionRecord.ExceptionAddress = (PVOID)(DWORD_PTR)contextRecord.Eip;
#endif
	exceptionRecord.NumberParameters;
	exceptionRecord.ExceptionInformation;

	UnHandledExceptionFilter( &exceptionPointers );
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlMiniDump::UnitTest()
{
	class CTest
	{
	public:
		int m_nNumber;
	};


	CNtlMiniDump::Start();

	
	CTest * pTest = (CTest*) NULL;

	pTest->m_nNumber = 1;
	

	CNtlMiniDump::Stop();

	return 0;
}

void CNtlMiniDump::SetDumpPath( const char * lptFilePath )
{
	_tcscpy_s( m_szDumpPath, MAX_PATH, lptFilePath );

	return;
}

#else // !_WIN32
//-----------------------------------------------------------------------------------
// Linux: SetUnhandledExceptionFilter + MiniDumpWriteDump become
//  * sigaction for SIGSEGV/SIGBUS/SIGFPE/SIGILL/SIGABRT/SIGSYS/SIGTRAP on an alternate signal stack;
//  * a text report "<DumpPath>/YYYY-MM-DD HH_MM_SS.<pid>.crash" (same name pattern as the .dmp files):
//    signal, fault address, registers, thread, backtrace (backtrace_symbols_fd) and /proc/self/maps,
//    written with async-signal-safe calls only; the backtrace is also printed to stderr;
//  * then the default action runs, so the kernel writes a core dump (Start raises the soft
//    RLIMIT_CORE to the hard limit; where it goes depends on /proc/sys/kernel/core_pattern).
// Symbolize offline: addr2line -e <exe> <address> (or open the core with gdb).
//-----------------------------------------------------------------------------------
#include <signal.h>
#include <execinfo.h>
#include <ucontext.h>
#include <sys/prctl.h>
#include <sys/resource.h>
#include <sys/syscall.h>
#include <sys/wait.h>

char CNtlMiniDump::m_szDumpPath[MAX_PATH + 1] = ".";

namespace
{
	const int			s_crashSignals[] = { SIGSEGV, SIGBUS, SIGFPE, SIGILL, SIGABRT, SIGSYS, SIGTRAP };
	const int			CRASH_SIGNAL_COUNT = (int)( sizeof( s_crashSignals ) / sizeof( s_crashSignals[0] ) );
	struct sigaction	s_previousActions[CRASH_SIGNAL_COUNT];
	bool				s_bInstalled = false;
	long				s_gmtOffset = 0;				// seconds east of UTC, taken in Start() (localtime is not signal-safe)
	volatile int		s_nCrashing = 0;				// first crashing thread writes the report
	char				s_szLastReport[MAX_PATH + 64] = "";

	const size_t		ALT_STACK_SIZE = 64 * 1024;
	thread_local void*	t_pAltStack = NULL;

	//------------------------------------------------------------------ async-signal-safe output
	void SafeWrite( int fd, const char* p, size_t n )
	{
		while( n > 0 )
		{
			ssize_t w = write( fd, p, n );
			if( w <= 0 )
			{
				if( w < 0 && EINTR == errno ) continue;
				return;
			}
			p += w;
			n -= (size_t)w;
		}
	}

	void SafeStr( int fd, const char* s )
	{
		SafeWrite( fd, s, strlen( s ) );
	}

	// unsigned number in base 10 or 16 into buf, returns length
	size_t FormatNum( char* buf, unsigned long long v, int base, int minWidth )
	{
		char tmp[32];
		size_t n = 0;
		do
		{
			unsigned d = (unsigned)( v % (unsigned)base );
			tmp[n++] = (char)( d < 10 ? '0' + d : 'a' + d - 10 );
			v /= (unsigned)base;
		} while( v && n < sizeof( tmp ) );
		while( (int)n < minWidth && n < sizeof( tmp ) )
			tmp[n++] = '0';
		for( size_t i = 0; i < n; ++i )
			buf[i] = tmp[n - 1 - i];
		buf[n] = '\0';
		return n;
	}

	void SafeNum( int fd, unsigned long long v, int base = 10 )
	{
		char buf[40];
		if( 16 == base )
			SafeStr( fd, "0x" );
		SafeWrite( fd, buf, FormatNum( buf, v, base, 16 == base ? 16 : 0 ) );
	}

	const char* SignalName( int sig )
	{
		switch( sig )
		{
		case SIGSEGV:	return "SIGSEGV (invalid memory access)";
		case SIGBUS:	return "SIGBUS (bus error)";
		case SIGFPE:	return "SIGFPE (arithmetic error)";
		case SIGILL:	return "SIGILL (illegal instruction)";
		case SIGABRT:	return "SIGABRT (abort)";
		case SIGSYS:	return "SIGSYS (bad system call)";
		case SIGTRAP:	return "SIGTRAP (trap / __debugbreak)";
		default:		return "signal";
		}
	}

	// civil date from days since 1970-01-01 (H. Hinnant), signal-safe replacement for localtime
	void CivilFromEpoch( long long t, int* y, int* mo, int* d, int* h, int* mi, int* s )
	{
		long long days = t / 86400;
		long long rem = t % 86400;
		if( rem < 0 ) { rem += 86400; --days; }
		*h = (int)( rem / 3600 ); *mi = (int)( rem % 3600 / 60 ); *s = (int)( rem % 60 );
		days += 719468;
		long long era = ( days >= 0 ? days : days - 146096 ) / 146097;
		unsigned doe = (unsigned)( days - era * 146097 );
		unsigned yoe = ( doe - doe / 1460 + doe / 36524 - doe / 146096 ) / 365;
		long long yy = (long long)yoe + era * 400;
		unsigned doy = doe - ( 365 * yoe + yoe / 4 - yoe / 100 );
		unsigned mp = ( 5 * doy + 2 ) / 153;
		*d = (int)( doy - ( 153 * mp + 2 ) / 5 + 1 );
		*mo = (int)( mp < 10 ? mp + 3 : mp - 9 );
		*y = (int)( yy + ( *mo <= 2 ? 1 : 0 ) );
	}

	// "<DumpPath>/YYYY-MM-DD HH_MM_SS.<pid>.<ext>" without snprintf (signal-safe)
	void BuildReportPath( char* out, size_t outSize, const char* ext )
	{
		int y, mo, d, h, mi, s;
		CivilFromEpoch( (long long)time( NULL ) + s_gmtOffset, &y, &mo, &d, &h, &mi, &s );

		size_t n = 0;
		const char* dir = CNtlMiniDump::GetDumpPath();
		for( ; *dir && n + 1 < outSize; ++dir )
			out[n++] = ( '\\' == *dir ) ? '/' : *dir;

		char tmp[64];
		size_t t = 0;
		tmp[t++] = '/';
		t += FormatNum( tmp + t, (unsigned)y, 10, 4 );	tmp[t++] = '-';
		t += FormatNum( tmp + t, (unsigned)mo, 10, 2 );	tmp[t++] = '-';
		t += FormatNum( tmp + t, (unsigned)d, 10, 2 );	tmp[t++] = ' ';
		t += FormatNum( tmp + t, (unsigned)h, 10, 2 );	tmp[t++] = '_';
		t += FormatNum( tmp + t, (unsigned)mi, 10, 2 );	tmp[t++] = '_';
		t += FormatNum( tmp + t, (unsigned)s, 10, 2 );	tmp[t++] = '.';
		t += FormatNum( tmp + t, (unsigned)getpid(), 10, 0 ); tmp[t++] = '.';
		for( const char* e = ext; *e && t + 1 < sizeof( tmp ); ++e )
			tmp[t++] = *e;
		for( size_t i = 0; i < t && n + 1 < outSize; ++i )
			out[n++] = tmp[i];
		out[n] = '\0';
	}

	void WriteThreadLine( int fd )
	{
		char szName[17] = { 0 };
		prctl( PR_GET_NAME, (unsigned long)szName, 0, 0, 0 );
		SafeStr( fd, "Thread    : " );
		SafeNum( fd, (unsigned long long)syscall( SYS_gettid ) );
		SafeStr( fd, " \"" );
		SafeStr( fd, szName );
		SafeStr( fd, "\"\n" );
	}

	void WriteBacktrace( int fd )
	{
		void* frames[64];
		int n = backtrace( frames, 64 );
		SafeStr( fd, "Backtrace (addr2line -e <exe> <address>):\n" );
		backtrace_symbols_fd( frames, n, fd );
	}

	void WriteMaps( int fd )
	{
		SafeStr( fd, "\nMemory map (/proc/self/maps):\n" );
		int maps = open( "/proc/self/maps", O_RDONLY | O_CLOEXEC );
		if( maps < 0 )
			return;
		char buf[4096];
		for( ;; )
		{
			ssize_t r = read( maps, buf, sizeof( buf ) );
			if( r < 0 && EINTR == errno ) continue;
			if( r <= 0 ) break;
			SafeWrite( fd, buf, (size_t)r );
		}
		close( maps );
	}

	void WriteRegisters( int fd, void* pContext )
	{
#if defined(__x86_64__)
		if( NULL == pContext )
			return;
		const ucontext_t* uc = (const ucontext_t*)pContext;
		static const struct { const char* name; int reg; } regs[] =
		{
			{ "RIP", REG_RIP }, { "RSP", REG_RSP }, { "RBP", REG_RBP }, { "RAX", REG_RAX },
			{ "RBX", REG_RBX }, { "RCX", REG_RCX }, { "RDX", REG_RDX }, { "RSI", REG_RSI },
			{ "RDI", REG_RDI }, { "R8 ", REG_R8 }, { "R9 ", REG_R9 }, { "R10", REG_R10 },
			{ "R11", REG_R11 }, { "R12", REG_R12 }, { "R13", REG_R13 }, { "R14", REG_R14 },
			{ "R15", REG_R15 },
		};
		SafeStr( fd, "Registers :\n" );
		for( size_t i = 0; i < sizeof( regs ) / sizeof( regs[0] ); ++i )
		{
			SafeStr( fd, "  " );
			SafeStr( fd, regs[i].name );
			SafeStr( fd, " = " );
			SafeNum( fd, (unsigned long long)uc->uc_mcontext.gregs[regs[i].reg], 16 );
			SafeStr( fd, ( i % 4 == 3 ) ? "\n" : "" );
		}
		SafeStr( fd, "\n" );
#else
		(void)fd; (void)pContext;
#endif
	}

	void WriteReport( int fd, int sig, siginfo_t* pInfo, void* pContext, const char* title )
	{
		SafeStr( fd, title );
		SafeStr( fd, "\nSignal    : " );
		if( sig > 0 )
		{
			SafeStr( fd, SignalName( sig ) );
			SafeStr( fd, " (" );
			SafeNum( fd, (unsigned long long)sig );
			SafeStr( fd, ")" );
			if( pInfo )
			{
				SafeStr( fd, " code " );
				SafeNum( fd, (unsigned long long)(unsigned)pInfo->si_code );
				SafeStr( fd, " address " );
				SafeNum( fd, (unsigned long long)(uintptr_t)pInfo->si_addr, 16 );
			}
		}
		else
		{
			SafeStr( fd, "none (snapshot)" );
		}
		SafeStr( fd, "\nProcess   : " );
		SafeNum( fd, (unsigned long long)getpid() );
		SafeStr( fd, "\n" );
		WriteThreadLine( fd );
		WriteRegisters( fd, pContext );
		WriteBacktrace( fd );
		WriteMaps( fd );
	}

	void CopyReportPath( const char* path )
	{
		size_t i = 0;
		for( ; path[i] && i + 1 < sizeof( s_szLastReport ); ++i )
			s_szLastReport[i] = path[i];
		s_szLastReport[i] = '\0';
	}

	void CrashHandler( int sig, siginfo_t* pInfo, void* pContext )
	{
		int savedErrno = errno;

		// SA_RESETHAND already restored the default action for sig. Only the first crashing
		// thread writes the report; others fall through to the default action (the process dies anyway).
		if( 0 == __atomic_exchange_n( &s_nCrashing, 1, __ATOMIC_SEQ_CST ) )
		{
			char szPath[MAX_PATH + 64];
			BuildReportPath( szPath, sizeof( szPath ), "crash" );
			CopyReportPath( szPath );

			SafeStr( STDERR_FILENO, "\n*** DBO server crash: " );
			SafeStr( STDERR_FILENO, SignalName( sig ) );
			SafeStr( STDERR_FILENO, ", report: " );
			SafeStr( STDERR_FILENO, szPath );
			SafeStr( STDERR_FILENO, "\n" );
			WriteThreadLine( STDERR_FILENO );
			WriteBacktrace( STDERR_FILENO );

			int fd = open( szPath, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0644 );
			if( fd >= 0 )
			{
				WriteReport( fd, sig, pInfo, pContext, "DBO server crash report" );
				close( fd );
			}
		}

		errno = savedErrno;

		// Faults (SIGSEGV from a bad pointer...) re-execute the instruction on return and die with the
		// default action, keeping the original registers in the core. Signals sent by raise/abort/kill
		// do not come back, so send them again (the default action is in place, SA_NODEFER is set).
		if( NULL == pInfo || pInfo->si_code <= 0 )
		{
			raise( sig );
		}
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlMiniDump::CNtlMiniDump(void)
{
	Start();
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
CNtlMiniDump::~CNtlMiniDump(void)
{
	Stop();
}


//-----------------------------------------------------------------------------------
//		Purpose	: install the crash handler (SetUnhandledExceptionFilter on Windows)
//		Return	:
//-----------------------------------------------------------------------------------
bool CNtlMiniDump::Start()
{
	// local time offset now: the handler cannot call localtime
	time_t now = time( NULL );
	struct tm local;
	if( localtime_r( &now, &local ) )
		s_gmtOffset = local.tm_gmtoff;

	// backtrace() loads libgcc on its first call (malloc): do it here, not in the handler
	void* warm[2];
	backtrace( warm, 2 );

	// allow core dumps up to the hard limit (the minidump equivalent)
	struct rlimit rl;
	if( 0 == getrlimit( RLIMIT_CORE, &rl ) && rl.rlim_cur != rl.rlim_max )
	{
		rl.rlim_cur = rl.rlim_max;
		setrlimit( RLIMIT_CORE, &rl );
	}
	prctl( PR_SET_DUMPABLE, 1, 0, 0, 0 );

	PrepareThread();

	if( s_bInstalled )
		return true;

	struct sigaction sa;
	memset( &sa, 0, sizeof( sa ) );
	sa.sa_sigaction = CrashHandler;
	sa.sa_flags = SA_SIGINFO | SA_ONSTACK | SA_RESETHAND | SA_NODEFER;
	sigemptyset( &sa.sa_mask );

	for( int i = 0; i < CRASH_SIGNAL_COUNT; ++i )
	{
		sigaction( s_crashSignals[i], &sa, &s_previousActions[i] );
	}

	s_bInstalled = true;
	return true;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::Stop()
{
	if( false == s_bInstalled )
		return;

	for( int i = 0; i < CRASH_SIGNAL_COUNT; ++i )
	{
		sigaction( s_crashSignals[i], &s_previousActions[i], NULL );
	}

	s_bInstalled = false;
}


//-----------------------------------------------------------------------------------
//		Purpose	: alternate signal stack for the calling thread (stack overflow reports)
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::PrepareThread()
{
	if( NULL != t_pAltStack )
		return;

	// keep a stack someone else (a sanitizer runtime) already installed
	stack_t current;
	if( 0 == sigaltstack( NULL, &current ) && 0 == ( current.ss_flags & SS_DISABLE ) )
		return;

	void* pStack = malloc( ALT_STACK_SIZE );
	if( NULL == pStack )
		return;

	stack_t ss;
	memset( &ss, 0, sizeof( ss ) );
	ss.ss_sp = pStack;
	ss.ss_size = ALT_STACK_SIZE;
	ss.ss_flags = 0;
	if( 0 != sigaltstack( &ss, NULL ) )
	{
		free( pStack );
		return;
	}

	t_pAltStack = pStack;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::ReleaseThread()
{
	if( NULL == t_pAltStack )
		return;

	stack_t current;
	if( 0 == sigaltstack( NULL, &current ) && current.ss_sp == t_pAltStack )
	{
		stack_t ss;
		memset( &ss, 0, sizeof( ss ) );
		ss.ss_flags = SS_DISABLE;
		sigaltstack( &ss, NULL );
	}

	free( t_pAltStack );
	t_pAltStack = NULL;
}


//-----------------------------------------------------------------------------------
//		Purpose	: report of the current thread without stopping the process
//				  ("<DumpPath>/....snapshot" text file). With DBO_SNAPSHOT_CORE=1 a forked
//				  copy of the process also aborts to leave a core dump of this moment.
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::Snapshot()
{
	char szPath[MAX_PATH + 64];
	BuildReportPath( szPath, sizeof( szPath ), "snapshot" );
	CopyReportPath( szPath );

	int fd = open( szPath, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0644 );
	if( fd >= 0 )
	{
		WriteReport( fd, 0, NULL, NULL, "DBO server snapshot (CNtlMiniDump::Snapshot, process keeps running)" );
		close( fd );
	}

	const char* pCore = getenv( "DBO_SNAPSHOT_CORE" );
	if( pCore && '1' == pCore[0] )
	{
		pid_t pid = fork();
		if( 0 == pid )
		{
			signal( SIGABRT, SIG_DFL );
			abort();
		}
		else if( pid > 0 )
		{
			int status = 0;
			waitpid( pid, &status, 0 );
		}
	}
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
int CNtlMiniDump::UnitTest()
{
	class CTest
	{
	public:
		int m_nNumber;
	};


	CNtlMiniDump::Start();


	CTest * volatile pTest = (CTest*) NULL;

	pTest->m_nNumber = 1;


	CNtlMiniDump::Stop();

	return 0;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
void CNtlMiniDump::SetDumpPath( const char * lptFilePath )
{
	_tcscpy_s( m_szDumpPath, MAX_PATH, lptFilePath );

	return;
}


//-----------------------------------------------------------------------------------
//		Purpose	:
//		Return	:
//-----------------------------------------------------------------------------------
const char* CNtlMiniDump::GetLastReportPath()
{
	return s_szLastReport;
}

#endif // _WIN32
