//*****************************************************************************
// net_loopback_test.cpp  (Linux L3)
//
// Loopback test of the REAL NtlNetwork classes on the epoll engine:
//  - echo server: CNtlNetwork + CNtlAcceptor + CNtlSession (accept path, AcceptEx emulation);
//  - outbound sessions: CNtlConnector + CNtlSession through the same CNtlNetwork (connect path),
//    ping-pong until a packet count is reached;
//  - many raw blocking TCP clients in parallel that speak the packet framing byte by byte
//    (STHeaderBase + PACKETDATA + payload, packetSequence per direction), with:
//      * random payload sizes, several packets per write, packets split in 1-byte writes;
//      * pipelined bursts with a tiny client receive buffer (forces the server's sends to
//        block -> deferred sends finished by the epoll poller);
//      * abortive closes (RST) in the middle of a stream;
//  - at the end: every server session must be closed and released by the monitor
//    (session lifecycle CLOSE -> SHUTDOWN -> DESTROY -> Release), all echoes verified.
//
// Exit code 0 = pass. Run under ASan and TSan by scripts/linux/net-test/run.sh.
//*****************************************************************************
#include "NtlBase.h"

#include "NtlNetwork.h"
#include "NtlSession.h"
#include "NtlSessionFactory.h"
#include "NtlAcceptor.h"
#include "NtlConnector.h"
#include <netinet/tcp.h>
#include "NtlPacket.h"
#include "NtlPacketSYS.h"
#include "NtlThread.h"
#include "NtlError.h"

#include <atomic>
#include <chrono>
#include <random>
#include <string>
#include <thread>
#include <vector>

namespace
{
	const SESSIONTYPE	SESSION_ECHO_SERVER = 101;
	const SESSIONTYPE	SESSION_PING_CLIENT = 102;

	const WORD			OP_ECHO			= 0x7001;
	const WORD			OP_ECHO_REPLY	= 0x7002;

	const int			MAX_TEST_PAYLOAD = 6000;		// bytes after the opcode

	// configuration (env overrides)
	int		g_nRawThreads		= 24;
	int		g_nSocketsPerThread	= 16;		// concurrent raw sockets per thread
	int		g_nPacketsPerSocket	= 40;
	int		g_nConnectors		= 6;
	int		g_nPingPong			= 200;		// packets per connector session
	WORD	g_wPort				= 0;

	CNtlNetwork *	g_pNetwork = NULL;

	std::atomic<long long>	g_serverEchoed{ 0 };
	std::atomic<long long>	g_serverBytes{ 0 };
	std::atomic<int>		g_serverSessionsLive{ 0 };
	std::atomic<int>		g_serverSessionsTotal{ 0 };
	std::atomic<int>		g_serverActive{ 0 };		// accepted and not yet destroyed
	std::atomic<int>		g_serverDispatchErrors{ 0 };
	std::atomic<int>		g_pingDone{ 0 };
	std::atomic<int>		g_pingErrors{ 0 };
	std::atomic<int>		g_pingSessionsLive{ 0 };
	std::atomic<long long>	g_rawVerified{ 0 };
	std::atomic<int>		g_rawErrors{ 0 };
	std::atomic<int>		g_rawAborts{ 0 };

	int EnvInt( const char* name, int def )
	{
		const char* v = getenv( name );
		return ( v && *v ) ? atoi( v ) : def;
	}

	// deterministic payload so the receiver can check every byte
	inline BYTE PayloadByte( unsigned seed, int i ) { return (BYTE)( ( seed * 131u + (unsigned)i * 7u ) & 0xFF ); }

	//-------------------------------------------------------------------------------------------
	// echo server session
	//-------------------------------------------------------------------------------------------
	class CEchoServerSession : public CNtlSession
	{
	public:
		CEchoServerSession() : CNtlSession( SESSION_ECHO_SERVER )
		{
			g_serverSessionsLive++;
			g_serverSessionsTotal++;
			SetControlFlag( CONTROL_FLAG_CHECK_OPCODE );
		}
		virtual ~CEchoServerSession()
		{
			g_serverSessionsLive--;
			if( m_bAccepted.load() )
				g_serverActive--;
		}

		virtual int OnAccept()
		{
			m_bAccepted.store( true );
			g_serverActive++;
			// small kernel send buffer so the pipelined bursts below fill it: sends then would
			// block and must be finished later by the epoll poller (deferred send path)
			int sndBuf = 4096;
			setsockopt( GetSocket().GetRawSocket(), SOL_SOCKET, SO_SNDBUF, &sndBuf, sizeof( sndBuf ) );
			int noDelay = 1;
			if( 0 != setsockopt( GetSocket().GetRawSocket(), IPPROTO_TCP, TCP_NODELAY, &noDelay, sizeof( noDelay ) ) )
				g_serverDispatchErrors++;
			return CNtlSession::OnAccept();
		}

		virtual DWORD GetMaxRecvPacketCount() { return 8; }
		virtual DWORD GetMaxSendPacketCount() { return 512; }
		virtual DWORD GetMaxRecvPacketSize() { return 16384; }
		virtual DWORD GetMaxSendPacketSize() { return 16384; }

		virtual int OnDispatch( CNtlPacket * pPacket )
		{
			PACKETDATA * pData = (PACKETDATA *) pPacket->GetPacketData();
			if( OP_ECHO != pData->wOpCode )
			{
				g_serverDispatchErrors++;
				return CNtlSession::OnDispatch( pPacket );
			}

			WORD wBody = pPacket->GetPacketDataSize();
			CNtlPacket reply( pPacket->GetPacketData(), wBody );
			( (PACKETDATA *) reply.GetPacketData() )->wOpCode = OP_ECHO_REPLY;

			int rc = g_pNetwork->Send( this, &reply );
			if( NTL_SUCCESS != rc )
			{
				// the peer may already be gone (abortive close tests): not an error of the engine
				return NTL_SUCCESS;
			}
			g_serverEchoed++;
			g_serverBytes += wBody;
			return NTL_SUCCESS;
		}

	private:
		std::atomic<bool>	m_bAccepted{ false };
	};

	//-------------------------------------------------------------------------------------------
	// outbound (connector) session: ping-pong
	//-------------------------------------------------------------------------------------------
	class CPingClientSession : public CNtlSession
	{
	public:
		CPingClientSession() : CNtlSession( SESSION_PING_CLIENT ), m_nSent( 0 ), m_nRecv( 0 ) { g_pingSessionsLive++; }
		virtual ~CPingClientSession() { g_pingSessionsLive--; }

		virtual DWORD GetMaxRecvPacketCount() { return 8; }
		virtual DWORD GetMaxSendPacketCount() { return 64; }
		virtual DWORD GetMaxRecvPacketSize() { return 16384; }
		virtual DWORD GetMaxSendPacketSize() { return 16384; }

		virtual int OnConnect()
		{
			CNtlSession::OnConnect();
			return SendNext();
		}

		virtual int OnDispatch( CNtlPacket * pPacket )
		{
			PACKETDATA * pData = (PACKETDATA *) pPacket->GetPacketData();
			if( OP_ECHO_REPLY != pData->wOpCode )
			{
				g_pingErrors++;
				return NTL_ERR_NET_PACKET_OPCODE_WRONG;
			}
			int len = (int)pPacket->GetPacketDataSize() - (int)sizeof( WORD );
			const BYTE * p = pPacket->GetPacketData() + sizeof( WORD );
			unsigned seed = (unsigned)( m_nRecv * 2654435761u );
			if( len != ExpectedLen( m_nRecv ) )
			{
				g_pingErrors++;
			}
			else
			{
				for( int i = 0; i < len; ++i )
				{
					if( p[i] != PayloadByte( seed, i ) ) { g_pingErrors++; break; }
				}
			}
			++m_nRecv;
			if( m_nRecv >= g_nPingPong )
			{
				g_pingDone++;
				return NTL_SUCCESS;
			}
			return SendNext();
		}

	private:
		static int ExpectedLen( int n ) { return ( n * 97 ) % 3000; }

		int SendNext()
		{
			int len = ExpectedLen( m_nSent );
			unsigned seed = (unsigned)( m_nSent * 2654435761u );
			std::vector<BYTE> body( sizeof( WORD ) + len );
			*(WORD *)&body[0] = OP_ECHO;
			for( int i = 0; i < len; ++i )
				body[sizeof( WORD ) + i] = PayloadByte( seed, i );
			CNtlPacket packet( body.data(), (WORD)body.size() );
			++m_nSent;
			int rc = g_pNetwork->Send( this, &packet );
			if( NTL_SUCCESS != rc )
				g_pingErrors++;
			return rc;
		}

		int m_nSent;
		int m_nRecv;
	};

	class CTestSessionFactory : public CNtlSessionFactory
	{
	public:
		virtual CNtlSession * CreateSession( SESSIONTYPE sessionType )
		{
			switch( sessionType )
			{
			case SESSION_ECHO_SERVER:	return new CEchoServerSession;
			case SESSION_PING_CLIENT:	return new CPingClientSession;
			default:					return NULL;
			}
		}
	};

	//-------------------------------------------------------------------------------------------
	// raw client (independent implementation of the wire format)
	//-------------------------------------------------------------------------------------------
	bool WriteAll( int fd, const BYTE* p, size_t n, bool bByteByByte )
	{
		while( n > 0 )
		{
			size_t chunk = bByteByByte ? 1 : n;
			ssize_t w = send( fd, p, chunk, MSG_NOSIGNAL );
			if( w < 0 && EINTR == errno ) continue;
			if( w <= 0 ) return false;
			p += w;
			n -= (size_t)w;
		}
		return true;
	}

	bool ReadAll( int fd, BYTE* p, size_t n )
	{
		while( n > 0 )
		{
			ssize_t r = recv( fd, p, n, 0 );
			if( r < 0 && EINTR == errno ) continue;
			if( r <= 0 ) return false;
			p += r;
			n -= (size_t)r;
		}
		return true;
	}

	struct RawConn
	{
		int			fd = -1;
		WORD		sendSeq = 0;
		WORD		recvSeq = 0;
		unsigned	id = 0;
	};

	void AppendPacket( std::vector<BYTE>& out, RawConn& c, int nPacket, int len )
	{
		size_t start = out.size();
		out.resize( start + PACKET_HEADSIZE + sizeof( WORD ) + len );
		STHeaderBase* h = (STHeaderBase*)&out[start];
		memset( h, 0, PACKET_HEADSIZE );
		h->wPacketLen = (WORD)( sizeof( WORD ) + len );
		h->bEncrypt = 0;
		h->packetSequence = c.sendSeq++;
		*(WORD*)&out[start + PACKET_HEADSIZE] = OP_ECHO;
		unsigned seed = c.id * 7919u + (unsigned)nPacket;
		for( int i = 0; i < len; ++i )
			out[start + PACKET_HEADSIZE + sizeof( WORD ) + i] = PayloadByte( seed, i );
	}

	bool ReadEcho( RawConn& c, int nPacket, int len )
	{
		BYTE hdr[PACKET_HEADSIZE];
		if( !ReadAll( c.fd, hdr, sizeof( hdr ) ) )
			return false;
		STHeaderBase* h = (STHeaderBase*)hdr;
		if( h->wPacketLen != sizeof( WORD ) + len || h->packetSequence != c.recvSeq )
		{
			fprintf( stderr, "raw %u: bad header len %u (want %u) seq %u (want %u)\n", c.id, (unsigned)h->wPacketLen,
					 (unsigned)( sizeof( WORD ) + len ), (unsigned)h->packetSequence, (unsigned)c.recvSeq );
			return false;
		}
		c.recvSeq++;
		std::vector<BYTE> body( h->wPacketLen );
		if( !ReadAll( c.fd, body.data(), body.size() ) )
			return false;
		if( OP_ECHO_REPLY != *(WORD*)&body[0] )
			return false;
		unsigned seed = c.id * 7919u + (unsigned)nPacket;
		for( int i = 0; i < len; ++i )
		{
			if( body[sizeof( WORD ) + i] != PayloadByte( seed, i ) )
				return false;
		}
		return true;
	}

	int ConnectRaw( int rcvBuf )
	{
		int fd = socket( AF_INET, SOCK_STREAM | SOCK_CLOEXEC, 0 );
		if( fd < 0 ) return -1;
		if( rcvBuf > 0 )
			setsockopt( fd, SOL_SOCKET, SO_RCVBUF, &rcvBuf, sizeof( rcvBuf ) );
		timeval tv = { 20, 0 };
		setsockopt( fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof( tv ) );
		sockaddr_in a;
		memset( &a, 0, sizeof( a ) );
		a.sin_family = AF_INET;
		a.sin_port = htons( g_wPort );
		a.sin_addr.s_addr = htonl( INADDR_LOOPBACK );
		for( int tries = 0; tries < 200; ++tries )
		{
			if( 0 == connect( fd, (sockaddr*)&a, sizeof( a ) ) )
				return fd;
			if( ECONNREFUSED != errno && EAGAIN != errno )
				break;
			std::this_thread::sleep_for( std::chrono::milliseconds( 20 ) );
		}
		close( fd );
		return -1;
	}

	void RawClientThread( int tid )
	{
		std::mt19937 rng( 1234u + (unsigned)tid );
		std::vector<RawConn> conns( g_nSocketsPerThread );
		for( int i = 0; i < g_nSocketsPerThread; ++i )
		{
			conns[i].id = (unsigned)( tid * 1000 + i );
			// every 4th socket: tiny receive buffer + pipelined bursts below
			conns[i].fd = ConnectRaw( ( i % 4 == 3 ) ? 2048 : 0 );
			if( conns[i].fd < 0 )
			{
				fprintf( stderr, "raw %u: connect failed errno %d\n", conns[i].id, errno );
				g_rawErrors++;
			}
		}

		for( int n = 0; n < g_nPacketsPerSocket; ++n )
		{
			for( int i = 0; i < g_nSocketsPerThread; ++i )
			{
				RawConn& c = conns[i];
				if( c.fd < 0 ) continue;

				// abortive close in the middle of the stream for a few sockets (RST, unread data)
				if( i % 8 == 5 && n == g_nPacketsPerSocket / 2 )
				{
					std::vector<BYTE> out;
					AppendPacket( out, c, n, 500 );
					WriteAll( c.fd, out.data(), out.size(), false );
					linger lg = { 1, 0 };
					setsockopt( c.fd, SOL_SOCKET, SO_LINGER, &lg, sizeof( lg ) );
					close( c.fd );
					c.fd = -1;
					g_rawAborts++;
					continue;
				}

				const int mode = (int)( rng() % 10 );
				if( i % 4 == 3 )
				{
					// pipelined burst: 12 packets of ~5 KB written before reading anything back
					const int burst = 12;
					std::vector<BYTE> out;
					std::vector<int> lens;
					for( int k = 0; k < burst; ++k )
					{
						int len = 4000 + (int)( rng() % 1500 );
						lens.push_back( len );
						AppendPacket( out, c, n * 100 + k, len );
					}
					if( !WriteAll( c.fd, out.data(), out.size(), false ) ) { g_rawErrors++; close( c.fd ); c.fd = -1; continue; }
					for( int k = 0; k < burst; ++k )
					{
						if( !ReadEcho( c, n * 100 + k, lens[k] ) ) { g_rawErrors++; close( c.fd ); c.fd = -1; break; }
						g_rawVerified++;
					}
				}
				else if( mode == 0 )
				{
					// one packet split into 1-byte writes (framing across many reads)
					int len = (int)( rng() % 300 );
					std::vector<BYTE> out;
					AppendPacket( out, c, n, len );
					if( !WriteAll( c.fd, out.data(), out.size(), true ) || !ReadEcho( c, n, len ) )
					{
						g_rawErrors++; close( c.fd ); c.fd = -1; continue;
					}
					g_rawVerified++;
				}
				else
				{
					// 1..4 packets coalesced in one write, random sizes up to MAX_TEST_PAYLOAD
					int cnt = 1 + (int)( rng() % 4 );
					std::vector<BYTE> out;
					std::vector<int> lens;
					for( int k = 0; k < cnt; ++k )
					{
						int len = (int)( rng() % ( MAX_TEST_PAYLOAD + 1 ) );
						lens.push_back( len );
						AppendPacket( out, c, n * 100 + k, len );
					}
					if( !WriteAll( c.fd, out.data(), out.size(), false ) ) { g_rawErrors++; close( c.fd ); c.fd = -1; continue; }
					for( int k = 0; k < cnt; ++k )
					{
						if( !ReadEcho( c, n * 100 + k, lens[k] ) ) { g_rawErrors++; close( c.fd ); c.fd = -1; break; }
						g_rawVerified++;
					}
				}
			}
		}

		for( size_t i = 0; i < conns.size(); ++i )
		{
			if( conns[i].fd >= 0 )
			{
				// graceful close: the server sees recv() == 0
				shutdown( conns[i].fd, SHUT_WR );
				BYTE b;
				while( recv( conns[i].fd, &b, 1, 0 ) > 0 ) {}
				close( conns[i].fd );
			}
		}
	}

	bool WaitFor( const char* what, int seconds, bool (*pred)() )
	{
		for( int i = 0; i < seconds * 10; ++i )
		{
			if( pred() ) return true;
			std::this_thread::sleep_for( std::chrono::milliseconds( 100 ) );
		}
		fprintf( stderr, "TIMEOUT waiting for %s\n", what );
		return pred();
	}
}

int main()
{
	setvbuf( stdout, NULL, _IOLBF, 0 );

	g_nRawThreads		= EnvInt( "NET_TEST_THREADS", g_nRawThreads );
	g_nSocketsPerThread	= EnvInt( "NET_TEST_SOCKETS", g_nSocketsPerThread );
	g_nPacketsPerSocket	= EnvInt( "NET_TEST_PACKETS", g_nPacketsPerSocket );
	g_nConnectors		= EnvInt( "NET_TEST_CONNECTORS", g_nConnectors );
	g_nPingPong			= EnvInt( "NET_TEST_PINGPONG", g_nPingPong );
	g_wPort				= (WORD)EnvInt( "NET_TEST_PORT", 41000 + (int)( getpid() % 2000 ) );

	printf( "net_loopback_test: port %u, %d raw threads x %d sockets x %d rounds, %d connectors x %d ping-pongs\n",
			(unsigned)g_wPort, g_nRawThreads, g_nSocketsPerThread, g_nPacketsPerSocket, g_nConnectors, g_nPingPong );

	CTestSessionFactory factory;
	CNtlNetwork * pNetwork = new CNtlNetwork;
	g_pNetwork = pNetwork;

	const int nMaxSessions = 4096;
	int rc = pNetwork->Create( &factory, "", nMaxSessions, 4, 0 );
	if( NTL_SUCCESS != rc )
	{
		fprintf( stderr, "CNtlNetwork::Create failed: %d\n", rc );
		return 1;
	}

	// acceptor: 1 port, up to 4096 sessions, 4000/20 = 200 pre-posted accepts
	CNtlAcceptor * pAcceptor = new CNtlAcceptor;
	rc = pAcceptor->Create( "127.0.0.1", g_wPort, 1, g_wPort, SESSION_ECHO_SERVER, nMaxSessions, 4000, 200, 200 );
	if( NTL_SUCCESS != rc ) { fprintf( stderr, "CNtlAcceptor::Create failed: %d\n", rc ); return 1; }
	rc = pNetwork->Associate( pAcceptor, true );
	if( NTL_SUCCESS != rc ) { fprintf( stderr, "Associate(acceptor) failed: %d\n", rc ); return 1; }

	// outbound sessions through CNtlConnector (each has its own retry thread)
	for( int i = 0; i < g_nConnectors; ++i )
	{
		CNtlConnector * pConnector = new CNtlConnector;
		pConnector->Create( "127.0.0.1", g_wPort, SESSION_PING_CLIENT, 1000, 1000 );
		rc = pNetwork->Associate( pConnector, true );
		if( NTL_SUCCESS != rc ) { fprintf( stderr, "Associate(connector) failed: %d\n", rc ); return 1; }
	}

	const auto t0 = std::chrono::steady_clock::now();

	std::vector<std::thread> raw;
	for( int t = 0; t < g_nRawThreads; ++t )
		raw.emplace_back( RawClientThread, t );
	for( size_t t = 0; t < raw.size(); ++t )
		raw[t].join();

	bool bOk = WaitFor( "connector ping-pongs", 60, [] { return g_pingDone.load() >= g_nConnectors; } );

	const double secs = std::chrono::duration<double>( std::chrono::steady_clock::now() - t0 ).count();

	// Every raw client is gone: their server sessions must be closed and released by the monitor
	// thread (1 s ticks: CLOSE -> SHUTDOWN/NETEVENT_CLOSE -> DESTROY -> NETEVENT_DESTROY -> Release).
	// The connector sessions (and their server peers) stay up: 2 * connectors remain.
	const int nExpectedLive = g_nConnectors;	// server-side peers of the connector sessions
	bOk = WaitFor( "server sessions released", 30, [] { return g_serverActive.load() <= g_nConnectors; } ) && bOk;

	// sessions still waiting in a pre-posted accept are CEchoServerSession objects too
	int nLiveServer = g_serverActive.load();
	int nAccepting = g_serverSessionsLive.load() - nLiveServer;

	NtlNetStats st;
	NtlNetGetStats( &st );

	printf( "\n=== results (%.2f s) ===\n", secs );
	printf( "server: sessions created %d, live %d (accepting %d, active %d, expected active %d), echoed %lld packets / %lld bytes, dispatch errors %d\n",
			g_serverSessionsTotal.load(), g_serverSessionsLive.load(), nAccepting, nLiveServer, nExpectedLive,
			g_serverEchoed.load(), g_serverBytes.load(), g_serverDispatchErrors.load() );
	printf( "raw clients: verified echoes %lld, errors %d, abortive closes %d\n", g_rawVerified.load(), g_rawErrors.load(), g_rawAborts.load() );
	printf( "connectors: done %d/%d, errors %d, live client sessions %d\n", g_pingDone.load(), g_nConnectors, g_pingErrors.load(), g_pingSessionsLive.load() );
	printf( "engine: recv immediate %llu deferred %llu, send immediate %llu deferred %llu, accepts %llu, cancelled %llu, tracked sockets %llu\n",
			st.immediateRecv, st.deferredRecv, st.immediateSend, st.deferredSend, st.accepts, st.cancelled, st.trackedSockets );

	if( g_rawErrors.load() ) bOk = false;
	if( g_pingErrors.load() ) bOk = false;
	if( g_serverDispatchErrors.load() ) bOk = false;
	if( nLiveServer != nExpectedLive ) { fprintf( stderr, "FAIL: %d active server sessions left, expected %d\n", nLiveServer, nExpectedLive ); bOk = false; }
	if( 0 == st.deferredRecv || 0 == st.deferredSend )
	{
		fprintf( stderr, "FAIL: deferred recv/send paths not exercised\n" );
		bOk = false;
	}

	// Shutdown: stop every thread (the servers do the same with tThreadFactory::CloseAll on exit).
	// CNtlNetwork::Destroy deletes its run objects while their auto-delete threads still own them
	// (same on Windows), so the test ends the process without running it.
	tThreadFactory::Instance().CloseAll();
	tThreadFactory::Instance().JoinAll();

	printf( "%s\n", bOk ? "PASS" : "FAIL" );
	fflush( stdout );
	_exit( bOk ? 0 : 1 );
}
