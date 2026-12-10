//***********************************************************************************
//	NtlPdhLinux.cpp - CNtlPdh on Linux (the Windows version uses PDH, NtlPdh.cpp)
//
//	Same class and the same counter paths NtlPerformance registers, read from /proc.
//	The process counters always measure the calling process (the server monitors
//	itself; the "(name)" part of the path is accepted and ignored). Counters that
//	Windows does not know are rejected the same way (RegisterCounter fails).
//	Start() writes a CSV log like PDH_LOG_TYPE_CSV: one header line, then one row
//	per UpdateLog() with a timestamp and every counter.
//***********************************************************************************
#if !defined(_WIN32)

#include "stdafx.h"
#include "NtlPdh.h"
#include "NtlError.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

namespace
{
	enum eCOUNTER
	{
		COUNTER_PROCESS_CPU,			// \Process(x)\% Processor Time
		COUNTER_TOTAL_CPU,				// \Processor(_Total)\% Processor Time
		COUNTER_AVAILABLE_BYTES,		// \Memory\Available Bytes
		COUNTER_SYSTEM_PAGE_FAULTS,		// \Memory\Page Faults/sec
		COUNTER_PROCESS_PAGE_FAULTS,	// \Process(x)\Page Faults/sec
		COUNTER_PROCESS_PAGEFILE,		// \Process(x)\Page File Bytes
		COUNTER_PROCESS_PRIVATE,		// \Process(x)\Private Bytes
		COUNTER_PROCESS_VIRTUAL,		// \Process(x)\Virtual Bytes
		COUNTER_PROCESS_WORKING_SET,	// \Process(x)\Working Set
	};

	struct sCOUNTER
	{
		eCOUNTER				type;
		unsigned long long		lastRaw;		// previous raw value (rates)
		unsigned long long		lastTotal;		// previous total ticks / time (rates)
		bool					primed;
	};

	struct sQUERY
	{
		FILE*		log;
	};

	unsigned long long NowNs()
	{
		struct timespec ts;
		clock_gettime( CLOCK_MONOTONIC, &ts );
		return (unsigned long long)ts.tv_sec * 1000000000ULL + (unsigned long long)ts.tv_nsec;
	}

	unsigned long long ReadKeyValue( const char* file, const char* key, unsigned long long scale )
	{
		FILE* f = fopen( file, "r" );
		if ( !f ) return 0;
		char line[256];
		size_t keyLen = strlen( key );
		unsigned long long v = 0;
		while ( fgets( line, sizeof( line ), f ) )
		{
			if ( strncmp( line, key, keyLen ) == 0 && ( line[keyLen] == ':' || line[keyLen] == ' ' ) )
			{
				v = strtoull( line + keyLen + 1, NULL, 10 ) * scale;
				break;
			}
		}
		fclose( f );
		return v;
	}

	// utime+stime (clock ticks) and minflt+majflt of this process
	void ReadSelfStat( unsigned long long& cpuTicks, unsigned long long& faults )
	{
		cpuTicks = faults = 0;
		FILE* f = fopen( "/proc/self/stat", "r" );
		if ( !f ) return;
		char buf[1024];
		if ( fgets( buf, sizeof( buf ), f ) )
		{
			const char* p = strrchr( buf, ')' );
			unsigned long long minflt = 0, majflt = 0, utime = 0, stime = 0;
			if ( p && sscanf( p + 2, "%*c %*d %*d %*d %*d %*d %*u %llu %*u %llu %*u %llu %llu", &minflt, &majflt, &utime, &stime ) == 4 )
			{
				cpuTicks = utime + stime;
				faults = minflt + majflt;
			}
		}
		fclose( f );
	}

	// busy and total jiffies of all CPUs
	void ReadSystemCpu( unsigned long long& busy, unsigned long long& total )
	{
		busy = total = 0;
		FILE* f = fopen( "/proc/stat", "r" );
		if ( !f ) return;
		unsigned long long v[10] = { 0 };
		if ( fscanf( f, "cpu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu", &v[0], &v[1], &v[2], &v[3], &v[4], &v[5], &v[6], &v[7], &v[8], &v[9] ) >= 4 )
		{
			for ( int i = 0; i < 8; ++i ) total += v[i];	// guest time is already in user/nice
			busy = total - v[3] - v[4];						// minus idle and iowait
		}
		fclose( f );
	}

	bool ParseCounter( const char* path, eCOUNTER& type )
	{
		if ( !path ) return false;
		std::string p( path );
		bool process = p.compare( 0, 9, "\\Process(" ) == 0;
		size_t close = p.find( ")\\" );
		std::string name = ( close != std::string::npos ) ? p.substr( close + 2 ) : std::string();
		if ( process )
		{
			if ( name == "% Processor Time" )	{ type = COUNTER_PROCESS_CPU; return true; }
			if ( name == "Page Faults/sec" )	{ type = COUNTER_PROCESS_PAGE_FAULTS; return true; }
			if ( name == "Page File Bytes" )	{ type = COUNTER_PROCESS_PAGEFILE; return true; }
			if ( name == "Private Bytes" )		{ type = COUNTER_PROCESS_PRIVATE; return true; }
			if ( name == "Virtual Bytes" )		{ type = COUNTER_PROCESS_VIRTUAL; return true; }
			if ( name == "Working Set" )		{ type = COUNTER_PROCESS_WORKING_SET; return true; }
			return false;	// e.g. "Working Bytes": not a Windows counter either
		}
		if ( p == "\\Processor(_Total)\\% Processor Time" )	{ type = COUNTER_TOTAL_CPU; return true; }
		if ( p == "\\Memory\\Available Bytes" )				{ type = COUNTER_AVAILABLE_BYTES; return true; }
		if ( p == "\\Memory\\Page Faults/sec" )				{ type = COUNTER_SYSTEM_PAGE_FAULTS; return true; }
		return false;
	}

	// Current value of a counter; rates and percentages use the previous sample (first sample: 0, like PDH).
	long long Sample( sCOUNTER& c )
	{
		static const long ticksPerSecond = sysconf( _SC_CLK_TCK ) > 0 ? sysconf( _SC_CLK_TCK ) : 100;
		unsigned long long raw = 0, total = 0;
		switch ( c.type )
		{
		case COUNTER_PROCESS_CPU:
		{
			unsigned long long faults;
			ReadSelfStat( raw, faults );
			total = NowNs();
			long long value = 0;
			if ( c.primed && total > c.lastTotal )
				value = (long long)( ( raw - c.lastRaw ) * 1000000000ULL / (unsigned long long)ticksPerSecond * 100ULL / ( total - c.lastTotal ) );
			c.lastRaw = raw; c.lastTotal = total; c.primed = true;
			return value;
		}
		case COUNTER_TOTAL_CPU:
		{
			ReadSystemCpu( raw, total );
			long long value = 0;
			if ( c.primed && total > c.lastTotal )
				value = (long long)( ( raw - c.lastRaw ) * 100ULL / ( total - c.lastTotal ) );
			c.lastRaw = raw; c.lastTotal = total; c.primed = true;
			return value;
		}
		case COUNTER_SYSTEM_PAGE_FAULTS:
		case COUNTER_PROCESS_PAGE_FAULTS:
		{
			if ( c.type == COUNTER_SYSTEM_PAGE_FAULTS )
				raw = ReadKeyValue( "/proc/vmstat", "pgfault", 1 );
			else
			{
				unsigned long long cpu;
				ReadSelfStat( cpu, raw );
			}
			total = NowNs();
			long long value = 0;
			if ( c.primed && total > c.lastTotal )
				value = (long long)( ( raw - c.lastRaw ) * 1000000000ULL / ( total - c.lastTotal ) );
			c.lastRaw = raw; c.lastTotal = total; c.primed = true;
			return value;
		}
		case COUNTER_AVAILABLE_BYTES:		return (long long)ReadKeyValue( "/proc/meminfo", "MemAvailable", 1024 );
		case COUNTER_PROCESS_PAGEFILE:
		case COUNTER_PROCESS_PRIVATE:		return (long long)( ReadKeyValue( "/proc/self/status", "RssAnon", 1024 ) + ReadKeyValue( "/proc/self/status", "VmSwap", 1024 ) );
		case COUNTER_PROCESS_VIRTUAL:		return (long long)ReadKeyValue( "/proc/self/status", "VmSize", 1024 );
		case COUNTER_PROCESS_WORKING_SET:	return (long long)ReadKeyValue( "/proc/self/status", "VmRSS", 1024 );
		}
		return 0;
	}
}

CNtlPdh::CNtlPdh()
{
	Init();
}

CNtlPdh::~CNtlPdh(void)
{
	Stop();
}

void CNtlPdh::Init()
{
	m_hQuery = NULL;
	m_hLog = NULL;
	m_dwCounterCount = 0;
	for ( DWORD dwIndex = 0; dwIndex < MAX_COUNTER_COUNT; dwIndex++ )
	{
		m_ahCounter[dwIndex] = NULL;
		m_astrCounterName[dwIndex].clear();
	}
}

int CNtlPdh::Prepare()
{
	Stop();
	m_hQuery = new sQUERY();
	( (sQUERY*)m_hQuery )->log = NULL;
	return NTL_SUCCESS;
}

int CNtlPdh::RegisterCounter(const char * lpszCounter)
{
	if ( MAX_COUNTER_COUNT <= m_dwCounterCount || NULL == m_hQuery )
		return NTL_FAIL;
	eCOUNTER type;
	if ( !ParseCounter( lpszCounter, type ) )
		return NTL_FAIL;
	sCOUNTER* c = new sCOUNTER();
	c->type = type;
	c->lastRaw = c->lastTotal = 0;
	c->primed = false;
	Sample( *c );	// prime rate counters
	m_ahCounter[m_dwCounterCount] = c;
	m_astrCounterName[m_dwCounterCount] = lpszCounter;
	m_dwCounterCount++;
	return NTL_SUCCESS;
}

int CNtlPdh::Start(const char * lpszFileName)
{
	if ( NULL == lpszFileName || NULL == m_hQuery )
		return NTL_SUCCESS;
	std::string file( lpszFileName );
	for ( char& ch : file ) if ( ch == '\\' ) ch = '/';
	if ( file.size() < 4 || file.compare( file.size() - 4, 4, ".csv" ) != 0 )
		file += ".csv";	// PDH adds the extension of the log type
	FILE* f = fopen( file.c_str(), "w" );
	if ( NULL == f )
		return NTL_FAIL;
	fprintf( f, "\"(PDH-CSV 4.0)\"" );
	for ( DWORD i = 0; i < m_dwCounterCount; ++i )
		fprintf( f, ",\"%s\"", m_astrCounterName[i].c_str() );
	fprintf( f, "\n" );
	fflush( f );
	( (sQUERY*)m_hQuery )->log = f;
	m_hLog = f;
	return NTL_SUCCESS;
}

void CNtlPdh::Stop()
{
	if ( m_hLog )
	{
		fclose( (FILE*)m_hLog );
		m_hLog = NULL;
	}
	if ( m_hQuery )
	{
		delete (sQUERY*)m_hQuery;
		m_hQuery = NULL;
	}
	m_dwCounterCount = 0;
	for ( DWORD dwIndex = 0; dwIndex < MAX_COUNTER_COUNT; dwIndex++ )
	{
		if ( m_ahCounter[dwIndex] )
		{
			delete (sCOUNTER*)m_ahCounter[dwIndex];
			m_ahCounter[dwIndex] = NULL;
		}
		m_astrCounterName[dwIndex].clear();
	}
}

LONG CNtlPdh::GetValue()
{
	if ( 0 == m_dwCounterCount || NULL == m_ahCounter[0] )
		return 0;
	long long v = Sample( *(sCOUNTER*)m_ahCounter[0] );
	return v > 0x7FFFFFFFLL ? 0x7FFFFFFF : (LONG)v;	// PDH_FMT_LONG saturates the same way
}

void CNtlPdh::UpdateLog()
{
	if ( NULL == m_hLog )
		return;
	FILE* f = (FILE*)m_hLog;
	time_t now = time( NULL );
	struct tm t;
	localtime_r( &now, &t );
	fprintf( f, "\"%02d/%02d/%04d %02d:%02d:%02d.000\"", t.tm_mon + 1, t.tm_mday, t.tm_year + 1900, t.tm_hour, t.tm_min, t.tm_sec );
	for ( DWORD i = 0; i < m_dwCounterCount; ++i )
		fprintf( f, ",\"%lld\"", m_ahCounter[i] ? Sample( *(sCOUNTER*)m_ahCounter[i] ) : 0LL );
	fprintf( f, "\n" );
	fflush( f );
}

int CNtlPdh::UnitTest()
{
	CNtlPdh pdh;
	if ( NTL_SUCCESS != pdh.Prepare() ) return NTL_FAIL;
	if ( NTL_SUCCESS != pdh.RegisterCounter( "\\Processor(_Total)\\% Processor Time" ) ) return NTL_FAIL;
	if ( NTL_SUCCESS != pdh.RegisterCounter( "\\Memory\\Available Bytes" ) ) return NTL_FAIL;
	if ( NTL_SUCCESS == pdh.RegisterCounter( "\\Process(x)\\Working Bytes" ) ) return NTL_FAIL;	// unknown on Windows too
	for ( int i = 0; i < 3; ++i )
	{
		LONG v = pdh.GetValue();
		if ( v < 0 || v > 100 ) return NTL_FAIL;
		usleep( 50000 );
	}
	return NTL_SUCCESS;
}

#endif // !_WIN32
