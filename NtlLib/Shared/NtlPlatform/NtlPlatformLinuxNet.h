//*****************************************************************************
// NtlPlatformLinuxNet.h
//
// Linux network layer for the server (phase L3). Included from the end of
// NtlPlatformLinux.h; do not include it directly.
//
// Design:
//  - IOCP is NOT emulated. NtlNetwork keeps its proactor contract (post an
//    operation with an sIOCONTEXT, a worker thread later runs CompleteIO with
//    the transferred byte count), and on Linux that contract is implemented by
//    a small readiness engine on epoll:
//      * NtlNetPort       : completion queue the worker threads block on
//                           (what the IOCP handle was for NtlIOCP and for the
//                           network processor queue).
//      * NtlNetRecv/Send  : try the syscall at once; if it would block, park
//                           the operation and let ONE poller thread finish it
//                           when epoll reports readiness. Every finished
//                           operation (also the immediate ones) is queued on
//                           the socket's port, never run inline, exactly like
//                           an overlapped WSARecv/WSASend completion.
//      * NtlNetAccept     : AcceptEx equivalent. The session pre-creates its
//                           socket as on Windows; when a connection arrives the
//                           accepted descriptor is moved onto that same fd
//                           number with dup3(), so CNtlSocket never changes.
//      * NtlNetOnSocketClose: must run before close(fd). Cancels the fd's
//                           pending operations with an error completion (what
//                           closesocket does to pending overlapped I/O) and
//                           removes it from epoll, so a reused fd number can
//                           never receive an old operation.
//  - Sends complete only when every byte is written (Windows overlapped send
//    semantics the send queues rely on). MSG_NOSIGNAL everywhere: no SIGPIPE.
//  - Error codes are errno values (WSAGetLastError() is errno on Linux).
//*****************************************************************************
#ifndef _NTL_PLATFORM_LINUX_NET_H_
#define _NTL_PLATFORM_LINUX_NET_H_

#if defined(_WIN32)
#	error "NtlPlatformLinuxNet.h is for non-Windows builds only"
#endif

#include <sys/uio.h>

//-----------------------------------------------------------------------------
// Winsock types / constants the network code names in signatures
//-----------------------------------------------------------------------------
typedef OVERLAPPED				WSAOVERLAPPED;
typedef OVERLAPPED*				LPWSAOVERLAPPED;

#ifndef WSAENOTSOCK
#	define WSAENOTSOCK			ENOTSOCK
#endif
#ifndef WSAEOPNOTSUPP
#	define WSAEOPNOTSUPP		EOPNOTSUPP
#endif
#ifndef WSAEBADF
#	define WSAEBADF				EBADF
#endif
#ifndef WSAEMFILE
#	define WSAEMFILE			EMFILE
#endif
#ifndef WSAEADDRNOTAVAIL
#	define WSAEADDRNOTAVAIL		EADDRNOTAVAIL
#endif
#ifndef WSAENETDOWN
#	define WSAENETDOWN			ENETDOWN
#endif
#ifndef WSAENETUNREACH
#	define WSAENETUNREACH		ENETUNREACH
#endif
#ifndef WSAEHOSTUNREACH
#	define WSAEHOSTUNREACH		EHOSTUNREACH
#endif
#ifndef WSA_OPERATION_ABORTED
#	define WSA_OPERATION_ABORTED	ECANCELED
#endif

#ifdef __cplusplus		// the engine API is C++ (C sources only need the types above)

//-----------------------------------------------------------------------------
// Completion port (a thread-safe queue of finished operations)
//-----------------------------------------------------------------------------
struct NtlNetPort;

// One finished operation. error == 0 means success (GetQueuedCompletionStatus
// returned TRUE); otherwise it is the errno of the failure and the operation
// failed (GQCS returned FALSE with a non-NULL overlapped).
struct NtlNetCompletion
{
	ULONG_PTR	key;		// completion key given at association (or by NtlNetPortPost)
	void*		ctx;		// the OVERLAPPED / sIOCONTEXT of the operation
	DWORD		bytes;		// bytes transferred
	int			error;		// 0 = success, errno otherwise
};

NtlNetPort*	NtlNetPortCreate( void );
// Destroys the port. Pending completions are dropped. No thread may wait on it anymore.
void		NtlNetPortDestroy( NtlNetPort* port );
// Queues a user completion (PostQueuedCompletionStatus).
// error = NTL_NET_USER_EVENT marks an application event (never an errno).
bool		NtlNetPortPost( NtlNetPort* port, ULONG_PTR key, void* ctx, DWORD bytes, int error );
#define		NTL_NET_USER_EVENT		(-0x4E54)
// Waits for one completion. dwMilliseconds = INFINITE blocks. Returns false on timeout.
bool		NtlNetPortGet( NtlNetPort* port, NtlNetCompletion* out, DWORD dwMilliseconds );
// Number of completions waiting (diagnostics).
size_t		NtlNetPortPending( NtlNetPort* port );

//-----------------------------------------------------------------------------
// Socket operations. All return 0 when the operation was started (its
// completion WILL be queued later, possibly right away) or an errno when it
// failed at once (no completion will be queued: the caller undoes its bookkeeping,
// like WSARecv returning SOCKET_ERROR with an error other than WSA_IO_PENDING).
//-----------------------------------------------------------------------------

// Binds the socket to a port (CreateIoCompletionPort(hSock, port, key)).
// The socket is switched to non-blocking mode. Listening sockets may get
// NtlNetAccept operations before they are associated; those complete once associated.
int			NtlNetAssociate( SOCKET s, NtlNetPort* port, ULONG_PTR key );

// Overlapped receive into bufs[0..count). At most one per socket at a time.
// Completes with the received bytes; 0 bytes = the peer closed (like WSARecv).
int			NtlNetRecv( SOCKET s, void* ctx, const WSABUF* bufs, DWORD count );

// Overlapped send of bufs[0..count). At most one per socket at a time.
// Completes when every byte was written, or with an error.
int			NtlNetSend( SOCKET s, void* ctx, const WSABUF* bufs, DWORD count );

// AcceptEx: waits for a connection on listenSocket and moves it onto
// acceptSocket (a socket created beforehand, as AcceptEx requires). Local and
// remote addresses are written to addrBuf (localLen + remoteLen bytes, each at
// least sizeof(sockaddr_in)); read them with NtlNetGetAcceptAddrs. The
// completion goes to the listening socket's port with its key (Windows does
// the same) and ctx. Socket options set on acceptSocket (keep-alive, linger,
// no-delay) are carried over to the accepted connection.
int			NtlNetAccept( SOCKET listenSocket, SOCKET acceptSocket, void* ctx, void* addrBuf, DWORD localLen, DWORD remoteLen );
void		NtlNetGetAcceptAddrs( void* addrBuf, DWORD localLen, DWORD remoteLen,
								  sockaddr** ppLocal, int* pLocalLen, sockaddr** ppRemote, int* pRemoteLen );

// Must be called right before close(s): cancels every pending operation of s
// (each one completes with ECANCELED) and forgets s. Safe for sockets the
// engine never saw. NtlNetCloseSocket = NtlNetOnSocketClose + close.
void		NtlNetOnSocketClose( SOCKET s );
int			NtlNetCloseSocket( SOCKET s );

// Engine statistics (tests / diagnostics).
struct NtlNetStats
{
	unsigned long long	immediateRecv;		// recv finished in the posting thread
	unsigned long long	deferredRecv;		// recv finished by the poller
	unsigned long long	immediateSend;
	unsigned long long	deferredSend;
	unsigned long long	accepts;
	unsigned long long	cancelled;			// operations cancelled by close
	unsigned long long	trackedSockets;		// sockets currently known
};
void		NtlNetGetStats( NtlNetStats* out );

#endif // __cplusplus

#endif // _NTL_PLATFORM_LINUX_NET_H_
