//*****************************************************************************
// crash_test.cpp  (Linux L3)
//
// Checks the Linux crash handling of CNtlMiniDump (signals + report + core):
// each case runs in a forked child that must die by the expected signal and
// leave "<dir>/YYYY-MM-DD HH_MM_SS.<pid>.crash" with the signal, the crashing
// thread's name and a backtrace. Snapshot() must write a report and keep running.
// Core files are disabled in the children (RLIMIT_CORE = 0) to keep the disk clean.
//*****************************************************************************
#include "NtlBase.h"
#include "NtlMiniDump.h"
#include "NtlThread.h"

#include <dirent.h>
#include <signal.h>
#include <sys/resource.h>
#include <sys/wait.h>

#include <string>

namespace
{
	std::string g_dir;

	void NoCores()
	{
		struct rlimit rl = { 0, 0 };
		setrlimit( RLIMIT_CORE, &rl );
	}

	std::string FindReport( pid_t pid, const char* ext )
	{
		std::string suffix = "." + std::to_string( (long)pid ) + "." + ext;
		DIR* d = opendir( g_dir.c_str() );
		if( !d ) return "";
		std::string found;
		while( dirent* e = readdir( d ) )
		{
			std::string n = e->d_name;
			if( n.size() > suffix.size() && 0 == n.compare( n.size() - suffix.size(), suffix.size(), suffix ) )
				found = g_dir + "/" + n;
		}
		closedir( d );
		return found;
	}

	std::string ReadFile( const std::string& path )
	{
		std::string s;
		FILE* f = fopen( path.c_str(), "rb" );
		if( !f ) return s;
		char buf[4096];
		size_t n;
		while( ( n = fread( buf, 1, sizeof( buf ), f ) ) > 0 )
			s.append( buf, n );
		fclose( f );
		return s;
	}

	//---------------------------------------------------------------- crash kinds
	struct sNode { int value; };

	class CNullRun : public CNtlRunObject
	{
	public:
		// UBSan (asan mode) would stop the deliberate null store before it reaches the signal handler
		__attribute__((no_sanitize("undefined"))) void Run()
		{
			sNode* volatile p = NULL;
			p->value = 42;		// SIGSEGV in a CNtlThread
		}
	};

	int Recurse( int n )
	{
		volatile char pad[1024];
		pad[0] = (char)n;
		return Recurse( n + 1 ) + pad[0];	// not a tail call
	}

	class COverflowRun : public CNtlRunObject
	{
	public:
		void Run() { Recurse( 0 ); }	// stack overflow -> SIGSEGV handled on the alternate stack
	};

	void RunInThread( CNtlRunObject* pRun, const char* name )
	{
		CNtlThread* pThread = tThreadFactory::Instance().CreateThread( pRun, name, true );
		pThread->Start();
		pThread->Join();
	}

	int CaseNull()		{ RunInThread( new CNullRun, "CrashNullPtr" ); return 0; }
	int CaseOverflow()	{ RunInThread( new COverflowRun, "CrashOverflow" ); return 0; }
	int CaseAbort()		{ abort(); return 0; }

	bool Check( const char* name, int (*fn)(), int expectedSignal, const char* expectText, const char* expectThread )
	{
		fflush( stdout );
		pid_t pid = fork();
		if( 0 == pid )
		{
			NoCores();
			CNtlMiniDump::SetDumpPath( g_dir.c_str() );
			CNtlMiniDump::Start();
			fn();
			_exit( 0 );		// must not get here
		}

		int status = 0;
		waitpid( pid, &status, 0 );
		bool ok = WIFSIGNALED( status ) && expectedSignal == WTERMSIG( status );
		std::string report = FindReport( pid, "crash" );
		std::string text = ReadFile( report );
		bool hasReport = !text.empty() && std::string::npos != text.find( expectText ) && std::string::npos != text.find( "Backtrace" );
		bool hasThread = NULL == expectThread || std::string::npos != text.find( expectThread );

		printf( "[%s] %s: died by signal %d (want %d), report %s%s%s\n", ok && hasReport && hasThread ? "ok" : "FAIL", name,
				WIFSIGNALED( status ) ? WTERMSIG( status ) : -1, expectedSignal, report.empty() ? "(none)" : report.c_str(),
				hasReport ? "" : " [missing text]", hasThread ? "" : " [missing thread name]" );
		return ok && hasReport && hasThread;
	}

	bool CheckSnapshot()
	{
		fflush( stdout );
		pid_t pid = fork();
		if( 0 == pid )
		{
			NoCores();
			CNtlMiniDump::SetDumpPath( g_dir.c_str() );
			CNtlMiniDump::Start();
			CNtlMiniDump::Snapshot();
			_exit( 7 );		// keeps running after the snapshot
		}
		int status = 0;
		waitpid( pid, &status, 0 );
		std::string text = ReadFile( FindReport( pid, "snapshot" ) );
		bool ok = WIFEXITED( status ) && 7 == WEXITSTATUS( status ) && std::string::npos != text.find( "Backtrace" );
		printf( "[%s] snapshot: process continued (exit %d), report %s\n", ok ? "ok" : "FAIL",
				WIFEXITED( status ) ? WEXITSTATUS( status ) : -1, text.empty() ? "(none)" : "written" );
		return ok;
	}
}

int main()
{
	setvbuf( stdout, NULL, _IOLBF, 0 );

	char tmpl[] = "/tmp/dbo-crash-test-XXXXXX";
	if( NULL == mkdtemp( tmpl ) )
	{
		perror( "mkdtemp" );
		return 1;
	}
	g_dir = tmpl;

	bool ok = true;
	ok = Check( "null pointer in CNtlThread", CaseNull, SIGSEGV, "SIGSEGV", "CrashNullPtr" ) && ok;
	ok = Check( "stack overflow in CNtlThread", CaseOverflow, SIGSEGV, "SIGSEGV", "CrashOverflow" ) && ok;
	ok = Check( "abort()", CaseAbort, SIGABRT, "SIGABRT", NULL ) && ok;
	ok = CheckSnapshot() && ok;

	std::string cmd = "rm -rf '" + g_dir + "'";
	if( 0 != system( cmd.c_str() ) ) {}

	printf( "%s\n", ok ? "PASS" : "FAIL" );
	return ok ? 0 : 1;
}
