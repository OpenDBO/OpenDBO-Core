//*****************************************************************************
// NtlPlatformLinuxNet.cpp
//
// epoll engine behind NtlNetwork on Linux (phase L3). See NtlPlatformLinuxNet.h.
//
// Threads:
//  - posting threads (workers, application, acceptor...) start operations and
//    try the syscall at once;
//  - ONE poller thread waits in epoll_wait and finishes operations that would
//    have blocked;
//  - the owner's worker threads take finished operations from the NtlNetPort.
//
// Locks (never taken in the other order):
//  SockState::m  ->  Engine::m_mapMutex  ->  NtlNetPort::m
// The map mutex is never held while a SockState mutex is being acquired.
//*****************************************************************************
#include "NtlPlatform.h"

#include <sys/epoll.h>
#include <sys/eventfd.h>
#include <sys/socket.h>
#include <sys/uio.h>
#include <netinet/tcp.h>

#include <atomic>
#include <chrono>
#include <condition_variable>
#include <deque>
#include <memory>
#include <mutex>
#include <thread>
#include <unordered_map>
#include <vector>

//-----------------------------------------------------------------------------
// Completion port
//-----------------------------------------------------------------------------
struct NtlNetPort
{
	std::mutex						m;
	std::condition_variable			cv;
	std::deque<NtlNetCompletion>	q;
	std::atomic<int>				refs{ 1 };		// owner + every socket associated with it
	std::atomic<bool>				dead{ false };	// destroyed by the owner: further posts are dropped
};

static void PortAddRef( NtlNetPort* p )
{
	if ( p ) p->refs.fetch_add( 1, std::memory_order_relaxed );
}

static void PortRelease( NtlNetPort* p )
{
	if ( p && 1 == p->refs.fetch_sub( 1, std::memory_order_acq_rel ) )
		delete p;
}

bool NtlNetPortPost( NtlNetPort* port, ULONG_PTR key, void* ctx, DWORD bytes, int error )
{
	if ( NULL == port || port->dead.load( std::memory_order_acquire ) )
		return false;

	{
		std::lock_guard<std::mutex> lock( port->m );
		NtlNetCompletion c;
		c.key = key;
		c.ctx = ctx;
		c.bytes = bytes;
		c.error = error;
		port->q.push_back( c );
	}
	port->cv.notify_one();
	return true;
}

bool NtlNetPortGet( NtlNetPort* port, NtlNetCompletion* out, DWORD dwMilliseconds )
{
	if ( NULL == port || NULL == out )
		return false;

	std::unique_lock<std::mutex> lock( port->m );
	if ( INFINITE == dwMilliseconds )
	{
		port->cv.wait( lock, [port] { return !port->q.empty(); } );
	}
	else if ( !port->cv.wait_for( lock, std::chrono::milliseconds( dwMilliseconds ), [port] { return !port->q.empty(); } ) )
	{
		return false;
	}

	*out = port->q.front();
	port->q.pop_front();
	return true;
}

size_t NtlNetPortPending( NtlNetPort* port )
{
	if ( NULL == port )
		return 0;
	std::lock_guard<std::mutex> lock( port->m );
	return port->q.size();
}

//-----------------------------------------------------------------------------
// Engine
//-----------------------------------------------------------------------------
namespace
{
	const uint64_t WAKE_TAG = ~(uint64_t)0;

	struct RecvOp
	{
		bool				active = false;
		void*				ctx = NULL;
		std::vector<iovec>	iov;
	};

	struct SendOp
	{
		bool				active = false;
		void*				ctx = NULL;
		std::vector<iovec>	iov;
		size_t				idx = 0;		// first iovec not fully sent
		size_t				total = 0;
		size_t				done = 0;
	};

	struct AcceptOp
	{
		int					target;
		void*				ctx;
		char*				addrBuf;
		DWORD				localLen;
		DWORD				remoteLen;
	};

	struct SockState
	{
		std::mutex				m;
		int						fd = -1;
		uint32_t				gen = 0;
		bool					closed = false;
		NtlNetPort*				port = NULL;	// holds a reference
		ULONG_PTR				key = 0;
		bool					inEpoll = false;
		bool					acceptRetry = false;	// accept hit EMFILE & co: re-armed by the poller timer
		bool					isListen = false;		// got NtlNetAccept operations (guarded by the map mutex)
		RecvOp					recv;
		SendOp					send;
		std::deque<AcceptOp>	accepts;

		~SockState() { PortRelease( port ); }
	};

	typedef std::shared_ptr<SockState> SockPtr;

	struct Stats
	{
		std::atomic<unsigned long long>	immediateRecv{ 0 };
		std::atomic<unsigned long long>	deferredRecv{ 0 };
		std::atomic<unsigned long long>	immediateSend{ 0 };
		std::atomic<unsigned long long>	deferredSend{ 0 };
		std::atomic<unsigned long long>	accepts{ 0 };
		std::atomic<unsigned long long>	cancelled{ 0 };
	};

	class Engine
	{
	public:
		Engine()
		{
			m_epfd = epoll_create1( EPOLL_CLOEXEC );
			m_evfd = eventfd( 0, EFD_NONBLOCK | EFD_CLOEXEC );
			if ( m_epfd < 0 || m_evfd < 0 )
			{
				fprintf( stderr, "[NtlNet] epoll/eventfd creation failed: errno %d\n", errno );
				return;
			}
			epoll_event ev;
			memset( &ev, 0, sizeof( ev ) );
			ev.events = EPOLLIN;
			ev.data.u64 = WAKE_TAG;
			epoll_ctl( m_epfd, EPOLL_CTL_ADD, m_evfd, &ev );
		}

		bool IsValid() const { return m_epfd >= 0 && m_evfd >= 0; }

		//----------------------------------------------------------------- poller life
		void AddPortRef()
		{
			std::lock_guard<std::mutex> lock( m_lifeMutex );
			if ( 0 == m_nPortRefs++ )
			{
				m_bStop.store( false );
				m_poller = std::thread( &Engine::PollerMain, this );
			}
		}

		void ReleasePortRef()
		{
			std::lock_guard<std::mutex> lock( m_lifeMutex );
			if ( m_nPortRefs > 0 && 0 == --m_nPortRefs )
			{
				m_bStop.store( true );
				Wake();
				if ( m_poller.joinable() )
					m_poller.join();
			}
		}

		//----------------------------------------------------------------- lookup
		SockPtr Find( int fd )
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			std::unordered_map<int, SockPtr>::iterator it = m_socks.find( fd );
			return it == m_socks.end() ? SockPtr() : it->second;
		}

		// Existing state, or a new one.
		//  bListen: the caller posts accepts on fd (the state is kept by NtlNetAssociate).
		//  bFresh : replace a state that is not a listening socket. A stale entry of a
		//           fd number closed without NtlNetOnSocketClose must not leak old
		//           operations into the new socket that got the same number.
		SockPtr FindOrCreate( int fd, bool bListen, bool bFresh, SockPtr* pReplaced )
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			SockPtr& slot = m_socks[fd];
			if ( slot && bFresh && !slot->isListen )
			{
				if ( pReplaced ) *pReplaced = slot;
				slot.reset();
			}
			if ( !slot )
			{
				slot = std::make_shared<SockState>();
				slot->fd = fd;
				slot->gen = ++m_nextGen;
			}
			if ( bListen )
				slot->isListen = true;
			return slot;
		}

		void SetAcceptTarget( int target, const SockPtr& listen )
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			m_acceptTargets[target] = listen;
		}

		void EraseAcceptTarget( int target )
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			m_acceptTargets.erase( target );
		}

		void Forget( int fd, SockPtr* pState, SockPtr* pListen )
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			std::unordered_map<int, SockPtr>::iterator it = m_socks.find( fd );
			if ( it != m_socks.end() )
			{
				*pState = it->second;
				m_socks.erase( it );
			}
			it = m_acceptTargets.find( fd );
			if ( it != m_acceptTargets.end() )
			{
				*pListen = it->second;
				m_acceptTargets.erase( it );
			}
		}

		size_t TrackedCount()
		{
			std::lock_guard<std::mutex> lock( m_mapMutex );
			return m_socks.size();
		}

		//----------------------------------------------------------------- arming (state locked)
		void Arm( SockState& st )
		{
			if ( st.closed || NULL == st.port || !IsValid() )
				return;

			uint32_t want = 0;
			if ( st.recv.active || ( !st.accepts.empty() && !st.acceptRetry ) )
				want |= EPOLLIN | EPOLLRDHUP;
			if ( st.send.active )
				want |= EPOLLOUT;
			if ( 0 == want )
				return;		// one-shot: nothing stays armed, so HUP/ERR cannot spin

			epoll_event ev;
			memset( &ev, 0, sizeof( ev ) );
			ev.events = want | EPOLLONESHOT;
			ev.data.u64 = ( (uint64_t)st.gen << 32 ) | (uint32_t)st.fd;

			if ( st.inEpoll )
			{
				if ( 0 == epoll_ctl( m_epfd, EPOLL_CTL_MOD, st.fd, &ev ) )
					return;
				if ( ENOENT != errno )
				{
					fprintf( stderr, "[NtlNet] epoll MOD fd %d failed: errno %d\n", st.fd, errno );
					return;
				}
				st.inEpoll = false;	// the kernel dropped it (fd number reused): add again
			}
			if ( 0 == epoll_ctl( m_epfd, EPOLL_CTL_ADD, st.fd, &ev ) )
				st.inEpoll = true;
			else
				fprintf( stderr, "[NtlNet] epoll ADD fd %d failed: errno %d\n", st.fd, errno );
		}

		void Disarm( SockState& st )
		{
			if ( st.inEpoll )
			{
				epoll_ctl( m_epfd, EPOLL_CTL_DEL, st.fd, NULL );
				st.inEpoll = false;
			}
		}

		//----------------------------------------------------------------- operations (state locked)
		// true = finished (completion queued or, when bImmediate, error returned in *pErr)
		bool DoRecv( SockState& st, bool bImmediate, int* pErr )
		{
			for ( ;; )
			{
				ssize_t r = readv( st.fd, st.recv.iov.data(), (int)st.recv.iov.size() );
				if ( r >= 0 )
				{
					st.recv.active = false;
					NtlNetPortPost( st.port, st.key, st.recv.ctx, (DWORD)r, 0 );
					( bImmediate ? m_stats.immediateRecv : m_stats.deferredRecv ).fetch_add( 1, std::memory_order_relaxed );
					return true;
				}
				int e = errno;
				if ( EINTR == e )
					continue;
				if ( EAGAIN == e || EWOULDBLOCK == e )
					return false;

				st.recv.active = false;
				if ( bImmediate )
					*pErr = e;		// WSARecv failing synchronously: no completion
				else
					NtlNetPortPost( st.port, st.key, st.recv.ctx, 0, e );
				return true;
			}
		}

		bool DoSend( SockState& st, bool bImmediate, int* pErr )
		{
			SendOp& op = st.send;
			while ( op.done < op.total )
			{
				msghdr msg;
				memset( &msg, 0, sizeof( msg ) );
				msg.msg_iov = op.iov.data() + op.idx;
				msg.msg_iovlen = op.iov.size() - op.idx;

				ssize_t r = sendmsg( st.fd, &msg, MSG_NOSIGNAL );
				if ( r < 0 )
				{
					int e = errno;
					if ( EINTR == e )
						continue;
					if ( EAGAIN == e || EWOULDBLOCK == e )
						return false;

					op.active = false;
					if ( bImmediate && 0 == op.done )
						*pErr = e;
					else
						NtlNetPortPost( st.port, st.key, op.ctx, (DWORD)op.done, e );
					return true;
				}

				op.done += (size_t)r;
				size_t left = (size_t)r;
				while ( left > 0 && op.idx < op.iov.size() )
				{
					iovec& v = op.iov[op.idx];
					if ( left >= v.iov_len )
					{
						left -= v.iov_len;
						v.iov_len = 0;
						++op.idx;
					}
					else
					{
						v.iov_base = (char*)v.iov_base + left;
						v.iov_len -= left;
						left = 0;
					}
				}
				while ( op.idx < op.iov.size() && 0 == op.iov[op.idx].iov_len )
					++op.idx;
			}

			op.active = false;
			NtlNetPortPost( st.port, st.key, op.ctx, (DWORD)op.total, 0 );
			( bImmediate ? m_stats.immediateSend : m_stats.deferredSend ).fetch_add( 1, std::memory_order_relaxed );
			return true;
		}

		static void CopySocketOptions( int from, int to )
		{
			int v = 0;
			socklen_t l = sizeof( v );
			if ( 0 == getsockopt( from, SOL_SOCKET, SO_KEEPALIVE, &v, &l ) && v )
			{
				setsockopt( to, SOL_SOCKET, SO_KEEPALIVE, &v, sizeof( v ) );
				const int tcpOpts[] = { TCP_KEEPIDLE, TCP_KEEPINTVL, TCP_KEEPCNT };
				for ( int opt : tcpOpts )
				{
					l = sizeof( v );
					if ( 0 == getsockopt( from, IPPROTO_TCP, opt, &v, &l ) )
						setsockopt( to, IPPROTO_TCP, opt, &v, sizeof( v ) );
				}
			}
			l = sizeof( v );
			if ( 0 == getsockopt( from, IPPROTO_TCP, TCP_NODELAY, &v, &l ) && v )
				setsockopt( to, IPPROTO_TCP, TCP_NODELAY, &v, sizeof( v ) );

			linger lg;
			l = sizeof( lg );
			if ( 0 == getsockopt( from, SOL_SOCKET, SO_LINGER, &lg, &l ) && lg.l_onoff )
				setsockopt( to, SOL_SOCKET, SO_LINGER, &lg, sizeof( lg ) );
		}

		void DoAccepts( SockState& st, const SockPtr& self )
		{
			while ( !st.accepts.empty() )
			{
				sockaddr_in remote;
				socklen_t rl = sizeof( remote );
				memset( &remote, 0, sizeof( remote ) );
				int nfd = accept4( st.fd, (sockaddr*)&remote, &rl, SOCK_NONBLOCK | SOCK_CLOEXEC );
				if ( nfd < 0 )
				{
					int e = errno;
					if ( EAGAIN == e || EWOULDBLOCK == e )
						return;
					// accept(2): these are errors of the pending connection, not of the listener
					if ( EINTR == e || ECONNABORTED == e || EPROTO == e || ENETDOWN == e || ENOPROTOOPT == e ||
						 EHOSTDOWN == e || ENONET == e || EHOSTUNREACH == e || EOPNOTSUPP == e || ENETUNREACH == e || EPERM == e )
						continue;
					if ( EMFILE == e || ENFILE == e || ENOBUFS == e || ENOMEM == e )
					{
						// out of descriptors/memory: retry later instead of spinning on a readable listener
						if ( !st.acceptRetry )
							fprintf( stderr, "[NtlNet] accept on fd %d: errno %d, retrying in %d ms\n", st.fd, e, ACCEPT_RETRY_MS );
						st.acceptRetry = true;
						AddRetry( self );
						return;
					}
					fprintf( stderr, "[NtlNet] accept on fd %d failed: errno %d\n", st.fd, e );
					return;
				}

				AcceptOp op = st.accepts.front();
				st.accepts.pop_front();
				EraseAcceptTarget( op.target );

				CopySocketOptions( op.target, nfd );
				// Move the connection onto the descriptor the session already owns
				// (AcceptEx accepts INTO a given socket). dup3 closes the placeholder.
				if ( dup3( nfd, op.target, O_CLOEXEC ) < 0 )
				{
					int e = errno;
					close( nfd );
					NtlNetPortPost( st.port, st.key, op.ctx, 0, e );
					continue;
				}
				close( nfd );

				sockaddr_in local;
				socklen_t ll = sizeof( local );
				memset( &local, 0, sizeof( local ) );
				getsockname( op.target, (sockaddr*)&local, &ll );

				memset( op.addrBuf, 0, (size_t)op.localLen + op.remoteLen );
				memcpy( op.addrBuf, &local, std::min( (size_t)op.localLen, sizeof( local ) ) );
				memcpy( op.addrBuf + op.localLen, &remote, std::min( (size_t)op.remoteLen, sizeof( remote ) ) );

				m_stats.accepts.fetch_add( 1, std::memory_order_relaxed );
				NtlNetPortPost( st.port, st.key, op.ctx, 0, 0 );
			}
		}

		void CancelAll( SockState& st )
		{
			if ( st.recv.active )
			{
				st.recv.active = false;
				NtlNetPortPost( st.port, st.key, st.recv.ctx, 0, ECANCELED );
				m_stats.cancelled.fetch_add( 1, std::memory_order_relaxed );
			}
			if ( st.send.active )
			{
				st.send.active = false;
				NtlNetPortPost( st.port, st.key, st.send.ctx, (DWORD)st.send.done, ECANCELED );
				m_stats.cancelled.fetch_add( 1, std::memory_order_relaxed );
			}
			while ( !st.accepts.empty() )
			{
				AcceptOp op = st.accepts.front();
				st.accepts.pop_front();
				EraseAcceptTarget( op.target );
				NtlNetPortPost( st.port, st.key, op.ctx, 0, ECANCELED );
				m_stats.cancelled.fetch_add( 1, std::memory_order_relaxed );
			}
		}

		//----------------------------------------------------------------- poller
		void Wake()
		{
			uint64_t one = 1;
			ssize_t r = write( m_evfd, &one, sizeof( one ) );
			(void)r;
		}

		void AddRetry( const SockPtr& st )
		{
			std::lock_guard<std::mutex> lock( m_retryMutex );
			m_retry.push_back( st );
		}

		void PollerMain()
		{
			const int MAX_EVENTS = 256;
			epoll_event events[MAX_EVENTS];

			while ( !m_bStop.load() )
			{
				bool bRetryPending;
				{
					std::lock_guard<std::mutex> lock( m_retryMutex );
					bRetryPending = !m_retry.empty();
				}

				int n = epoll_wait( m_epfd, events, MAX_EVENTS, bRetryPending ? ACCEPT_RETRY_MS : -1 );
				if ( n < 0 )
				{
					if ( EINTR == errno )
						continue;
					fprintf( stderr, "[NtlNet] epoll_wait failed: errno %d\n", errno );
					std::this_thread::sleep_for( std::chrono::milliseconds( 10 ) );
					continue;
				}

				for ( int i = 0; i < n; ++i )
				{
					if ( WAKE_TAG == events[i].data.u64 )
					{
						uint64_t v;
						ssize_t r = read( m_evfd, &v, sizeof( v ) );
						(void)r;
						continue;
					}

					int fd = (int)( events[i].data.u64 & 0xFFFFFFFFu );
					uint32_t gen = (uint32_t)( events[i].data.u64 >> 32 );
					SockPtr st = Find( fd );
					if ( !st || st->gen != gen )
						continue;	// closed meanwhile (its operations were cancelled)

					std::lock_guard<std::mutex> lock( st->m );
					if ( st->closed )
						continue;

					uint32_t ev = events[i].events;
					int unused = 0;
					if ( !st->accepts.empty() && ( ev & ( EPOLLIN | EPOLLERR | EPOLLHUP ) ) )
						DoAccepts( *st, st );
					if ( st->recv.active && ( ev & ( EPOLLIN | EPOLLRDHUP | EPOLLERR | EPOLLHUP ) ) )
						DoRecv( *st, false, &unused );
					if ( st->send.active && ( ev & ( EPOLLOUT | EPOLLERR | EPOLLHUP ) ) )
						DoSend( *st, false, &unused );
					Arm( *st );
				}

				if ( bRetryPending )
				{
					std::vector<std::weak_ptr<SockState> > retry;
					{
						std::lock_guard<std::mutex> lock( m_retryMutex );
						retry.swap( m_retry );
					}
					for ( size_t i = 0; i < retry.size(); ++i )
					{
						SockPtr st = retry[i].lock();
						if ( !st )
							continue;
						std::lock_guard<std::mutex> lock( st->m );
						st->acceptRetry = false;
						Arm( *st );
					}
				}
			}
		}

		//----------------------------------------------------------------- data
		static const int						ACCEPT_RETRY_MS = 200;

		int										m_epfd = -1;
		int										m_evfd = -1;

		std::mutex								m_mapMutex;
		std::unordered_map<int, SockPtr>		m_socks;
		std::unordered_map<int, SockPtr>		m_acceptTargets;	// accept target fd -> listening socket
		uint32_t								m_nextGen = 0;

		std::mutex								m_retryMutex;
		std::vector<std::weak_ptr<SockState> >	m_retry;

		std::mutex								m_lifeMutex;
		int										m_nPortRefs = 0;
		std::thread								m_poller;
		std::atomic<bool>						m_bStop{ false };

		Stats									m_stats;
	};

	// Never destroyed: sockets may be closed by static destructors after main().
	Engine& GetEngine()
	{
		static Engine* s_pEngine = new Engine;
		return *s_pEngine;
	}

	void FillIov( std::vector<iovec>& iov, const WSABUF* bufs, DWORD count, size_t* pTotal )
	{
		iov.resize( count );
		size_t total = 0;
		for ( DWORD i = 0; i < count; ++i )
		{
			iov[i].iov_base = bufs[i].buf;
			iov[i].iov_len = bufs[i].len;
			total += bufs[i].len;
		}
		if ( pTotal ) *pTotal = total;
	}
}

//-----------------------------------------------------------------------------
// Public API
//-----------------------------------------------------------------------------
NtlNetPort* NtlNetPortCreate( void )
{
	Engine& e = GetEngine();
	if ( !e.IsValid() )
	{
		errno = ENOSYS;
		return NULL;
	}
	NtlNetPort* p = new NtlNetPort;
	e.AddPortRef();
	return p;
}

void NtlNetPortDestroy( NtlNetPort* port )
{
	if ( NULL == port )
		return;
	port->dead.store( true, std::memory_order_release );
	{
		std::lock_guard<std::mutex> lock( port->m );
		port->q.clear();
	}
	GetEngine().ReleasePortRef();
	PortRelease( port );
}

int NtlNetAssociate( SOCKET s, NtlNetPort* port, ULONG_PTR key )
{
	if ( INVALID_SOCKET == s )
		return EBADF;
	if ( NULL == port )
		return EINVAL;

	int fl = fcntl( s, F_GETFL, 0 );
	if ( fl < 0 )
		return errno;
	if ( !( fl & O_NONBLOCK ) && fcntl( s, F_SETFL, fl | O_NONBLOCK ) < 0 )
		return errno;

	Engine& e = GetEngine();
	SockPtr replaced;
	SockPtr st = e.FindOrCreate( s, false, true, &replaced );
	if ( replaced )
	{
		std::lock_guard<std::mutex> lock( replaced->m );
		replaced->closed = true;
		e.CancelAll( *replaced );
	}

	std::lock_guard<std::mutex> lock( st->m );
	if ( st->port != port )
	{
		PortAddRef( port );
		PortRelease( st->port );
		st->port = port;
	}
	st->key = key;
	e.Arm( *st );		// listening socket with accepts posted before the association
	return 0;
}

int NtlNetRecv( SOCKET s, void* ctx, const WSABUF* bufs, DWORD count )
{
	if ( INVALID_SOCKET == s )
		return EBADF;
	if ( NULL == bufs || 0 == count )
		return EINVAL;

	Engine& e = GetEngine();
	SockPtr st = e.Find( s );
	if ( !st )
		return ENOTSOCK;		// not associated (or already closed)

	std::lock_guard<std::mutex> lock( st->m );
	if ( st->closed )
		return EBADF;
	if ( NULL == st->port )
		return EINVAL;
	if ( st->recv.active )
		return EALREADY;		// one outstanding receive per socket (all NtlNetwork needs)

	st->recv.active = true;
	st->recv.ctx = ctx;
	FillIov( st->recv.iov, bufs, count, NULL );

	int err = 0;
	if ( e.DoRecv( *st, true, &err ) )
		return err;

	e.Arm( *st );
	return 0;
}

int NtlNetSend( SOCKET s, void* ctx, const WSABUF* bufs, DWORD count )
{
	if ( INVALID_SOCKET == s )
		return EBADF;
	if ( NULL == bufs )
		return EINVAL;

	Engine& e = GetEngine();
	SockPtr st = e.Find( s );
	if ( !st )
		return ENOTSOCK;

	std::lock_guard<std::mutex> lock( st->m );
	if ( st->closed )
		return EBADF;
	if ( NULL == st->port )
		return EINVAL;
	if ( st->send.active )
		return EALREADY;

	SendOp& op = st->send;
	op.active = true;
	op.ctx = ctx;
	op.idx = 0;
	op.done = 0;
	FillIov( op.iov, bufs, count, &op.total );

	int err = 0;
	if ( e.DoSend( *st, true, &err ) )
		return err;

	e.Arm( *st );
	return 0;
}

int NtlNetAccept( SOCKET listenSocket, SOCKET acceptSocket, void* ctx, void* addrBuf, DWORD localLen, DWORD remoteLen )
{
	if ( INVALID_SOCKET == listenSocket || INVALID_SOCKET == acceptSocket )
		return EBADF;
	if ( NULL == addrBuf || localLen < sizeof( sockaddr_in ) || remoteLen < sizeof( sockaddr_in ) )
		return EINVAL;

	int fl = fcntl( listenSocket, F_GETFL, 0 );
	if ( fl < 0 )
		return errno;
	if ( !( fl & O_NONBLOCK ) && fcntl( listenSocket, F_SETFL, fl | O_NONBLOCK ) < 0 )
		return errno;

	Engine& e = GetEngine();
	SockPtr st = e.FindOrCreate( listenSocket, true, false, NULL );
	e.SetAcceptTarget( acceptSocket, st );

	std::lock_guard<std::mutex> lock( st->m );
	if ( st->closed )
	{
		e.EraseAcceptTarget( acceptSocket );
		return EBADF;
	}

	AcceptOp op;
	op.target = acceptSocket;
	op.ctx = ctx;
	op.addrBuf = (char*)addrBuf;
	op.localLen = localLen;
	op.remoteLen = remoteLen;
	st->accepts.push_back( op );

	e.Arm( *st );		// no-op until the listening socket is associated
	return 0;
}

void NtlNetGetAcceptAddrs( void* addrBuf, DWORD localLen, DWORD remoteLen,
						   sockaddr** ppLocal, int* pLocalLen, sockaddr** ppRemote, int* pRemoteLen )
{
	(void)remoteLen;
	char* p = (char*)addrBuf;
	if ( ppLocal )		*ppLocal = (sockaddr*)p;
	if ( pLocalLen )	*pLocalLen = (int)sizeof( sockaddr_in );
	if ( ppRemote )		*ppRemote = (sockaddr*)( p + localLen );
	if ( pRemoteLen )	*pRemoteLen = (int)sizeof( sockaddr_in );
}

void NtlNetOnSocketClose( SOCKET s )
{
	if ( INVALID_SOCKET == s )
		return;

	Engine& e = GetEngine();
	SockPtr st, listen;
	e.Forget( s, &st, &listen );

	if ( st )
	{
		std::lock_guard<std::mutex> lock( st->m );
		st->closed = true;
		e.Disarm( *st );
		e.CancelAll( *st );
	}

	// s was waiting in an AcceptEx: take that operation back (closesocket on the
	// accept socket aborts AcceptEx on Windows too).
	if ( listen )
	{
		std::lock_guard<std::mutex> lock( listen->m );
		for ( std::deque<AcceptOp>::iterator it = listen->accepts.begin(); it != listen->accepts.end(); ++it )
		{
			if ( it->target == s )
			{
				void* ctx = it->ctx;
				listen->accepts.erase( it );
				NtlNetPortPost( listen->port, listen->key, ctx, 0, ECANCELED );
				break;
			}
		}
	}
}

int NtlNetCloseSocket( SOCKET s )
{
	if ( INVALID_SOCKET == s )
		return 0;
	NtlNetOnSocketClose( s );
	return close( s );
}

void NtlNetGetStats( NtlNetStats* out )
{
	if ( NULL == out )
		return;
	Engine& e = GetEngine();
	out->immediateRecv	= e.m_stats.immediateRecv.load();
	out->deferredRecv	= e.m_stats.deferredRecv.load();
	out->immediateSend	= e.m_stats.immediateSend.load();
	out->deferredSend	= e.m_stats.deferredSend.load();
	out->accepts		= e.m_stats.accepts.load();
	out->cancelled		= e.m_stats.cancelled.load();
	out->trackedSockets	= e.TrackedCount();
}
