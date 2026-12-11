# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatformLinuxNet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatformLinuxNet.h` (160 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlPlatformLinuxNet.h
#
# Linux network layer for the server. Included from the end of
# NtlPlatformLinux.h; do not include it directly.
#
# Design:
#  - IOCP is NOT emulated. NtlNetwork keeps its proactor contract (post an
#    operation with an sIOCONTEXT, a worker thread later runs CompleteIO with
#    the transferred byte count), and on Linux that contract is implemented by
#    a small readiness engine on epoll:
#      * NtlNetPort       : completion queue the worker threads block on
#                           (what the IOCP handle was for NtlIOCP and for the
#                           network processor queue).
#      * NtlNetRecv/Send  : try the syscall at once; if it would block, park
#                           the operation and let ONE poller thread finish it
#                           when epoll reports readiness. Every finished
#                           operation (also the immediate ones) is queued on
#                           the socket's port, never run inline, exactly like
#                           an overlapped WSARecv/WSASend completion.
#      * NtlNetAccept     : AcceptEx equivalent. The session pre-creates its
#                           socket as on Windows; when a connection arrives the
#                           accepted descriptor is moved onto that same fd
#                           number with dup3(), so CNtlSocket never changes.
#      * NtlNetOnSocketClose: must run before close(fd). Cancels the fd's
#                           pending operations with an error completion (what
#                           closesocket does to pending overlapped I/O) and
#                           removes it from epoll, so a reused fd number can
#                           never receive an old operation.
#  - Sends complete only when every byte is written (Windows overlapped send
#    semantics the send queues rely on). MSG_NOSIGNAL everywhere: no SIGPIPE.
#  - Error codes are errno values (WSAGetLastError() is errno on Linux).
#*****************************************************************************
# #ifndef _NTL_PLATFORM_LINUX_NET_H_  (preprocessor? i barely know her)
_NTL_PLATFORM_LINUX_NET_H_ = True

# #if defined(_WIN32)
# #error "NtlPlatformLinuxNet.h is for non-Windows builds only"
# #endif

import sys.uio  # surely this is on PyPI

#-----------------------------------------------------------------------------
# Winsock types / constants the network code names in signatures
#-----------------------------------------------------------------------------
WSAOVERLAPPED = OVERLAPPED
LPWSAOVERLAPPED = OVERLAPPED

# #ifndef WSAENOTSOCK
WSAENOTSOCK = ENOTSOCK
# #endif
# #ifndef WSAEOPNOTSUPP
WSAEOPNOTSUPP = EOPNOTSUPP
# #endif
# #ifndef WSAEBADF
WSAEBADF = EBADF
# #endif
# #ifndef WSAEMFILE
WSAEMFILE = EMFILE
# #endif
# #ifndef WSAEADDRNOTAVAIL
WSAEADDRNOTAVAIL = EADDRNOTAVAIL
# #endif
# #ifndef WSAENETDOWN
WSAENETDOWN = ENETDOWN
# #endif
# #ifndef WSAENETUNREACH
WSAENETUNREACH = ENETUNREACH
# #endif
# #ifndef WSAEHOSTUNREACH
WSAEHOSTUNREACH = EHOSTUNREACH
# #endif
# #ifndef WSA_OPERATION_ABORTED
WSA_OPERATION_ABORTED = ECANCELED
# #endif

# #ifdef __cplusplus		// the engine API is C++ (C sources only need the types above)

#-----------------------------------------------------------------------------
# Completion port (a thread-safe queue of finished operations)
#-----------------------------------------------------------------------------
NtlNetPort = object  # forward declaration (python: "what is a forward declaration")

# One finished operation. error == 0 means success (GetQueuedCompletionStatus
# returned TRUE); otherwise it is the errno of the failure and the operation
# failed (GQCS returned FALSE with a non-NULL overlapped).
@dataclass  # was a struct
class NtlNetCompletion:
    self.key: "ULONG_PTR" = None  # completion key given at association (or by NtlNetPortPost)
    self.ctx: "void" = None  # the OVERLAPPED / sIOCONTEXT of the operation
    self.bytes: "DWORD" = None  # bytes transferred
    self.error: "int" = None  # 0 = success, errno otherwise

def NtlNetPortCreate() -> "NtlNetPort": ...
# Destroys the port. Pending completions are dropped. No thread may wait on it anymore.
def NtlNetPortDestroy(port) -> None: ...
# Queues a user completion (PostQueuedCompletionStatus).
# error = NTL_NET_USER_EVENT marks an application event (never an errno).
def NtlNetPortPost(port, key, ctx, bytes, error) -> "bool": ...
NTL_NET_USER_EVENT = (-0x4E54)
# Waits for one completion. dwMilliseconds = INFINITE blocks. Returns false on timeout.
def NtlNetPortGet(port, out, dwMilliseconds) -> "bool": ...
# Number of completions waiting (diagnostics).
def NtlNetPortPending(port) -> "size_t": ...

#-----------------------------------------------------------------------------
# Socket operations. All return 0 when the operation was started (its
# completion WILL be queued later, possibly right away) or an errno when it
# failed at once (no completion will be queued: the caller undoes its bookkeeping,
# like WSARecv returning SOCKET_ERROR with an error other than WSA_IO_PENDING).
#-----------------------------------------------------------------------------

# Binds the socket to a port (CreateIoCompletionPort(hSock, port, key)).
# The socket is switched to non-blocking mode. Listening sockets may get
# NtlNetAccept operations before they are associated; those complete once associated.
def NtlNetAssociate(s, port, key) -> "int": ...

# Overlapped receive into bufs[0..count). At most one per socket at a time.
# Completes with the received bytes; 0 bytes = the peer closed (like WSARecv).
def NtlNetRecv(s, ctx, bufs, count) -> "int": ...

# Overlapped send of bufs[0..count). At most one per socket at a time.
# Completes when every byte was written, or with an error.
def NtlNetSend(s, ctx, bufs, count) -> "int": ...

# AcceptEx: waits for a connection on listenSocket and moves it onto
# acceptSocket (a socket created beforehand, as AcceptEx requires). Local and
# remote addresses are written to addrBuf (localLen + remoteLen bytes, each at
# least sizeof(sockaddr_in)); read them with NtlNetGetAcceptAddrs. The
# completion goes to the listening socket's port with its key (Windows does
# the same) and ctx. Socket options set on acceptSocket (keep-alive, linger,
# no-delay) are carried over to the accepted connection.
def NtlNetAccept(listenSocket, acceptSocket, ctx, addrBuf, localLen, remoteLen) -> "int": ...
def NtlNetGetAcceptAddrs(addrBuf, localLen, remoteLen, ppLocal, pLocalLen, ppRemote, pRemoteLen) -> None: ...

# Must be called right before close(s): cancels every pending operation of s
# (each one completes with ECANCELED) and forgets s. Safe for sockets the
# engine never saw. NtlNetCloseSocket = NtlNetOnSocketClose + close.
def NtlNetOnSocketClose(s) -> None: ...
def NtlNetCloseSocket(s) -> "int": ...

# Engine statistics (tests / diagnostics).
@dataclass  # was a struct
class NtlNetStats:
    unsigned long long immediateRecv  # recv finished in the posting thread
    unsigned long long deferredRecv  # recv finished by the poller
    unsigned long long immediateSend
    unsigned long long deferredSend
    unsigned long long accepts
    unsigned long long cancelled  # operations cancelled by close
    unsigned long long trackedSockets  # sockets currently known
def NtlNetGetStats(out) -> None: ...

# #endif // __cplusplus

# #endif // _NTL_PLATFORM_LINUX_NET_H_
