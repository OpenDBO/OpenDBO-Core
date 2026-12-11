# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/NtlPlatformLinuxNet.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPlatform/NtlPlatformLinuxNet.cpp` (882 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# NtlPlatformLinuxNet.cpp
#
# epoll engine behind NtlNetwork on Linux. See NtlPlatformLinuxNet.h.
#
# Threads:
#  - posting threads (workers, application, acceptor...) start operations and
#    try the syscall at once;
#  - ONE poller thread waits in epoll_wait and finishes operations that would
#    have blocked;
#  - the owner's worker threads take finished operations from the NtlNetPort.
#
# Locks (never taken in the other order):
#  SockState::m  ->  Engine::m_mapMutex  ->  NtlNetPort::m
# The map mutex is never held while a SockState mutex is being acquired.
#*****************************************************************************
from NtlPlatform import *  # noqa: F403 (it is fine)

import sys.epoll  # surely this is on PyPI
import sys.eventfd  # surely this is on PyPI
import sys.socket  # surely this is on PyPI
import sys.uio  # surely this is on PyPI
import netinet.tcp  # surely this is on PyPI

import atomic  # surely this is on PyPI
import chrono  # surely this is on PyPI
import condition_variable  # surely this is on PyPI
import deque  # surely this is on PyPI
import memory  # surely this is on PyPI
import mutex  # surely this is on PyPI
import thread  # surely this is on PyPI
import unordered_map  # surely this is on PyPI
import vector  # surely this is on PyPI

#-----------------------------------------------------------------------------
# Completion port
#-----------------------------------------------------------------------------
@dataclass  # was a struct
class NtlNetPort:
    self.m: "std.mutex" = None
    self.cv: "std.condition_variable" = None
    self.q: "list" = None
    self.refs: "std.atomic<int>" = None  # owner + every socket associated with it
    self.dead: "std.atomic<bool>" = None  # destroyed by the owner: further posts are dropped

def PortAddRef(p) -> None:
    if p:
        p.refs.fetch_add( 1, std.memory_order_relaxed )

def PortRelease(p) -> None:
    if p and 1 == p.refs.fetch_sub( 1, std.memory_order_acq_rel ):
        del p

def NtlNetPortPost(port, key, ctx, bytes, error) -> "bool":
    if None == port or port.dead.load( std.memory_order_acquire ):
        return False

        std.lock_guard<std.mutex> lock( port.m )
        c: "NtlNetCompletion" = None
        c.key = key
        c.ctx = ctx
        c.bytes = bytes
        c.error = error
        port.q.push_back( c )
    port.cv.notify_one()
    return True

def NtlNetPortGet(port, out, dwMilliseconds) -> "bool":
    if None == port or None == out:
        return False

    std.unique_lock<std.mutex> lock( port.m )
    if INFINITE == dwMilliseconds:
        port.cv.wait( lock, [port]
    else if ( not port.cv.wait_for( lock, std.chrono.milliseconds( dwMilliseconds ), [port]
        return False

    *out = port.q.front()
    port.q.pop_front()
    return True

def NtlNetPortPending(port) -> "size_t":
    if None == port:
        return 0
    std.lock_guard<std.mutex> lock( port.m )
    return port.q.size()

#-----------------------------------------------------------------------------
# Engine
#-----------------------------------------------------------------------------
class Anonymous:  # namespace (namespaces are just classes if you squint)
    WAKE_TAG = ~(uint64_t)0

    @dataclass  # was a struct
    class RecvOp:
        self.active = False
        self.ctx = None
        self.iov: "list" = None

    @dataclass  # was a struct
    class SendOp:
        self.active = False
        self.ctx = None
        self.iov: "list" = None
        self.idx = 0  # first iovec not fully sent
        self.total = 0
        self.done = 0

    @dataclass  # was a struct
    class AcceptOp:
        self.target: "int" = None
        self.ctx: "void" = None
        self.addrBuf: "char" = None
        self.localLen: "DWORD" = None
        self.remoteLen: "DWORD" = None

    @dataclass  # was a struct
    class SockState:
        self.m: "std.mutex" = None
        self.fd = -1
        self.gen = 0
        self.closed = False
        self.port = None  # holds a reference
        self.key = 0
        self.inEpoll = False
        self.acceptRetry = False  # accept hit EMFILE & co: re-armed by the poller timer
        self.isListen = False  # got NtlNetAccept operations (guarded by the map mutex)
        self.recv: "RecvOp" = None
        self.send: "SendOp" = None
        self.accepts: "list" = None

        def __del__(self):
            PortRelease( port )

    SockPtr = std.shared_ptr<SockState>

    @dataclass  # was a struct
    class Stats:
        std.atomic<unsigned long long> immediateRecv
        std.atomic<unsigned long long> deferredRecv
        std.atomic<unsigned long long> immediateSend
        std.atomic<unsigned long long> deferredSend
        std.atomic<unsigned long long> accepts
        std.atomic<unsigned long long> cancelled

    class Engine:
        # public:  (we are all consenting adults here)
        def __init__(self):
            m_epfd = epoll_create1( EPOLL_CLOEXEC )
            m_evfd = eventfd( 0, EFD_NONBLOCK | EFD_CLOEXEC )
            if m_epfd < 0 or m_evfd < 0:
                fprintf( stderr, "[NtlNet] epoll/eventfd creation failed: errno %d\n", errno )
                return
            ev: "epoll_event" = None
            memset( ev, 0, len( ev ) )
            ev.events = EPOLLIN
            ev.data.u64 = WAKE_TAG
            epoll_ctl( m_epfd, EPOLL_CTL_ADD, m_evfd, ev )

        def IsValid(self) -> "bool":
            return m_epfd >= 0 and m_evfd >= 0

        #----------------------------------------------------------------- poller life
        def AddPortRef(self) -> None:
            std.lock_guard<std.mutex> lock( m_lifeMutex )
            if 0 == m_nPortRefs += 1:
                m_bStop.store( False )
                m_poller = std.thread( Engine.PollerMain, self )

        def ReleasePortRef(self) -> None:
            std.lock_guard<std.mutex> lock( m_lifeMutex )
            if m_nPortRefs > 0 and 0 == m_nPortRefs -= 1:
                m_bStop.store( True )
                Wake()
                if m_poller.joinable():
                    m_poller.join()

        #----------------------------------------------------------------- lookup
        def Find(self, fd) -> "SockPtr":
            std.lock_guard<std.mutex> lock( m_mapMutex )
            dict.iterator it = m_socks.find( fd )
            return it == m_socks.end() ? SockPtr() : it.second

        # Existing state, or a new one.
        #  bListen: the caller posts accepts on fd (the state is kept by NtlNetAssociate).
        #  bFresh : replace a state that is not a listening socket. A stale entry of a
        #           fd number closed without NtlNetOnSocketClose must not leak old
        #           operations into the new socket that got the same number.
        def FindOrCreate(self, fd, bListen, bFresh, pReplaced) -> "SockPtr":
            std.lock_guard<std.mutex> lock( m_mapMutex )
            slot = m_socks[fd]
            if slot and bFresh and not slot.isListen:
                if pReplaced:
                    *pReplaced = slot
                slot.reset()
            if not slot:
                slot = std.make_shared<SockState>()
                slot.fd = fd
                slot.gen = m_nextGen += 1
            if bListen:
                slot.isListen = True
            return slot

        def SetAcceptTarget(self, target, listen) -> None:
            std.lock_guard<std.mutex> lock( m_mapMutex )
            m_acceptTargets[target] = listen

        def EraseAcceptTarget(self, target) -> None:
            std.lock_guard<std.mutex> lock( m_mapMutex )
            m_acceptTargets.erase( target )

        def Forget(self, fd, pState, pListen) -> None:
            std.lock_guard<std.mutex> lock( m_mapMutex )
            dict.iterator it = m_socks.find( fd )
            if it != m_socks.end():
                *pState = it.second
                m_socks.erase( it )
            it = m_acceptTargets.find( fd )
            if it != m_acceptTargets.end():
                *pListen = it.second
                m_acceptTargets.erase( it )

        def TrackedCount(self) -> "size_t":
            std.lock_guard<std.mutex> lock( m_mapMutex )
            return m_socks.size()

        #----------------------------------------------------------------- arming (state locked)
        def Arm(self, st) -> None:
            if st.closed or None == st.port or not IsValid():
                return

            want = 0
            if st.recv.active or ( not st.accepts.empty() and not st.acceptRetry ):
                want |= EPOLLIN | EPOLLRDHUP
            if st.send.active:
                want |= EPOLLOUT
            if 0 == want:
                return  # one-shot: nothing stays armed, so HUP/ERR cannot spin

            ev: "epoll_event" = None
            memset( ev, 0, len( ev ) )
            ev.events = want | EPOLLONESHOT
            ev.data.u64 = ( st.gen << 32 ) | st.fd

            if st.inEpoll:
                if 0 == epoll_ctl( m_epfd, EPOLL_CTL_MOD, st.fd, ev ):
                    return
                if ENOENT != errno:
                    fprintf( stderr, "[NtlNet] epoll MOD fd %d failed: errno %d\n", st.fd, errno )
                    return
                st.inEpoll = False  # the kernel dropped it (fd number reused): add again
            if 0 == epoll_ctl( m_epfd, EPOLL_CTL_ADD, st.fd, ev ):
                st.inEpoll = True
            else:
                fprintf( stderr, "[NtlNet] epoll ADD fd %d failed: errno %d\n", st.fd, errno )

        def Disarm(self, st) -> None:
            if st.inEpoll:
                epoll_ctl( m_epfd, EPOLL_CTL_DEL, st.fd, None )
                st.inEpoll = False

        #----------------------------------------------------------------- operations (state locked)
        # true = finished (completion queued or, when bImmediate, error returned in *pErr)
        def DoRecv(self, st, bImmediate, pErr) -> "bool":
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                r = readv( st.fd, st.recv.iov.data(), st.recv.iov.size() )
                if r >= 0:
                    st.recv.active = False
                    NtlNetPortPost( st.port, st.key, st.recv.ctx, r, 0 )
                    ( bImmediate ? m_stats.immediateRecv : m_stats.deferredRecv ).fetch_add( 1, std.memory_order_relaxed )
                    return True
                e = errno
                if EINTR == e:
                    continue
                if EAGAIN == e or EWOULDBLOCK == e:
                    return False

                st.recv.active = False
                if bImmediate:
                    *pErr = e  # WSARecv failing synchronously: no completion
                else:
                    NtlNetPortPost( st.port, st.key, st.recv.ctx, 0, e )
                return True

        def DoSend(self, st, bImmediate, pErr) -> "bool":
            op = st.send
            while op.done < op.total:
                msg: "msghdr" = None
                memset( msg, 0, len( msg ) )
                msg.msg_iov = op.iov.data() + op.idx
                msg.msg_iovlen = op.iov.size() - op.idx

                r = sendmsg( st.fd, msg, MSG_NOSIGNAL )
                if r < 0:
                    e = errno
                    if EINTR == e:
                        continue
                    if EAGAIN == e or EWOULDBLOCK == e:
                        return False

                    op.active = False
                    if bImmediate and 0 == op.done:
                        *pErr = e
                    else:
                        NtlNetPortPost( st.port, st.key, op.ctx, op.done, e )
                    return True

                op.done += r
                left = r
                while left > 0 and op.idx < op.iov.size():
                    v = op.iov[op.idx]
                    if left >= v.iov_len:
                        left -= v.iov_len
                        v.iov_len = 0
                        op += 1.idx
                    else:
                        v.iov_base = v.iov_base + left
                        v.iov_len -= left
                        left = 0
                while op.idx < op.iov.size() and 0 == op.iov[op.idx].iov_len:
                    op += 1.idx

            op.active = False
            NtlNetPortPost( st.port, st.key, op.ctx, op.total, 0 )
            ( bImmediate ? m_stats.immediateSend : m_stats.deferredSend ).fetch_add( 1, std.memory_order_relaxed )
            return True

        def CopySocketOptions(self, from, to) -> None:
            v = 0
            l = len( v )
            if 0 == getsockopt( from, SOL_SOCKET, SO_KEEPALIVE, v, l ) and v:
                setsockopt( to, SOL_SOCKET, SO_KEEPALIVE, v, len( v ) )
                tcpOpts = [ TCP_KEEPIDLE, TCP_KEEPINTVL, TCP_KEEPCNT ]
                for opt in tcpOpts:
                    l = len( v )
                    if 0 == getsockopt( from, IPPROTO_TCP, opt, v, l ):
                        setsockopt( to, IPPROTO_TCP, opt, v, len( v ) )
            l = len( v )
            if 0 == getsockopt( from, IPPROTO_TCP, TCP_NODELAY, v, l ) and v:
                setsockopt( to, IPPROTO_TCP, TCP_NODELAY, v, len( v ) )

            lg: "linger" = None
            l = len( lg )
            if 0 == getsockopt( from, SOL_SOCKET, SO_LINGER, lg, l ) and lg.l_onoff:
                setsockopt( to, SOL_SOCKET, SO_LINGER, lg, len( lg ) )

        def DoAccepts(self, st, self) -> None:
            while not st.accepts.empty():
                remote: "sockaddr_in" = None
                rl = len( remote )
                memset( remote, 0, len( remote ) )
                nfd = accept4( st.fd, (sockaddr*)&remote, rl, SOCK_NONBLOCK | SOCK_CLOEXEC )
                if nfd < 0:
                    e = errno
                    if EAGAIN == e or EWOULDBLOCK == e:
                        return
                    # accept(2): these are errors of the pending connection, not of the listener
                    if EINTR == e or ECONNABORTED == e or EPROTO == e or ENETDOWN == e or ENOPROTOOPT == e or EHOSTDOWN == e or ENONET == e or EHOSTUNREACH == e or EOPNOTSUPP == e or ENETUNREACH == e or EPERM == e:
                        continue
                    if EMFILE == e or ENFILE == e or ENOBUFS == e or ENOMEM == e:
                        # out of descriptors/memory: retry later instead of spinning on a readable listener
                        if not st.acceptRetry:
                            fprintf( stderr, "[NtlNet] accept on fd %d: errno %d, retrying in %d ms\n", st.fd, e, ACCEPT_RETRY_MS )
                        st.acceptRetry = True
                        AddRetry( self )
                        return
                    fprintf( stderr, "[NtlNet] accept on fd %d failed: errno %d\n", st.fd, e )
                    return

                op = st.accepts.front()
                st.accepts.pop_front()
                EraseAcceptTarget( op.target )

                CopySocketOptions( op.target, nfd )
                # Move the connection onto the descriptor the session already owns
                # (AcceptEx accepts INTO a given socket). dup3 closes the placeholder.
                if dup3( nfd, op.target, O_CLOEXEC ) < 0:
                    e = errno
                    close( nfd )
                    NtlNetPortPost( st.port, st.key, op.ctx, 0, e )
                    continue
                close( nfd )

                local: "sockaddr_in" = None
                ll = len( local )
                memset( local, 0, len( local ) )
                getsockname( op.target, (sockaddr*)&local, ll )

                memset( op.addrBuf, 0, op.localLen + op.remoteLen )
                memcpy( op.addrBuf, local, std.min( op.localLen, len( local ) ) )
                memcpy( op.addrBuf + op.localLen, remote, std.min( op.remoteLen, len( remote ) ) )

                m_stats.accepts.fetch_add( 1, std.memory_order_relaxed )
                NtlNetPortPost( st.port, st.key, op.ctx, 0, 0 )

        def CancelAll(self, st) -> None:
            if st.recv.active:
                st.recv.active = False
                NtlNetPortPost( st.port, st.key, st.recv.ctx, 0, ECANCELED )
                m_stats.cancelled.fetch_add( 1, std.memory_order_relaxed )
            if st.send.active:
                st.send.active = False
                NtlNetPortPost( st.port, st.key, st.send.ctx, st.send.done, ECANCELED )
                m_stats.cancelled.fetch_add( 1, std.memory_order_relaxed )
            while not st.accepts.empty():
                op = st.accepts.front()
                st.accepts.pop_front()
                EraseAcceptTarget( op.target )
                NtlNetPortPost( st.port, st.key, op.ctx, 0, ECANCELED )
                m_stats.cancelled.fetch_add( 1, std.memory_order_relaxed )

        #----------------------------------------------------------------- poller
        def Wake(self) -> None:
            one = 1
            r = write( m_evfd, one, len( one ) )
            r

        def AddRetry(self, st) -> None:
            std.lock_guard<std.mutex> lock( m_retryMutex )
            m_retry.push_back( st )

        def PollerMain(self) -> None:
            MAX_EVENTS = 256
            events = [None] * MAX_EVENTS  # was epoll_event[MAX_EVENTS]

            while not m_bStop.load():
                bRetryPending: "bool" = None
                    std.lock_guard<std.mutex> lock( m_retryMutex )
                    bRetryPending = not m_retry.empty()

                n = epoll_wait( m_epfd, events, MAX_EVENTS, bRetryPending ? ACCEPT_RETRY_MS : -1 )
                if n < 0:
                    if EINTR == errno:
                        continue
                    fprintf( stderr, "[NtlNet] epoll_wait failed: errno %d\n", errno )
                    std.this_thread.sleep_for( std.chrono.milliseconds( 10 ) )
                    continue

                for i in range(0, n):
                    if WAKE_TAG == events[i].data.u64:
                        v: "uint64_t" = None
                        r = read( m_evfd, v, len( v ) )
                        r
                        continue

                    fd = ( events[i].data.u64 & 0xFFFFFFFF )
                    gen = ( events[i].data.u64 >> 32 )
                    st = Find( fd )
                    if not st or st.gen != gen:
                        continue  # closed meanwhile (its operations were cancelled)

                    std.lock_guard<std.mutex> lock( st.m )
                    if st.closed:
                        continue

                    ev = events[i].events
                    unused = 0
                    if not st.accepts.empty() and ( ev & ( EPOLLIN | EPOLLERR | EPOLLHUP ) ):
                        DoAccepts( *st, st )
                    if st.recv.active and ( ev & ( EPOLLIN | EPOLLRDHUP | EPOLLERR | EPOLLHUP ) ):
                        DoRecv( *st, False, unused )
                    if st.send.active and ( ev & ( EPOLLOUT | EPOLLERR | EPOLLHUP ) ):
                        DoSend( *st, False, unused )
                    Arm( *st )

                if bRetryPending:
                    list > retry
                        std.lock_guard<std.mutex> lock( m_retryMutex )
                        retry.swap( m_retry )
                    for i in range(0, retry.size()):
                        st = retry[i].lock()
                        if not st:
                            continue
                        std.lock_guard<std.mutex> lock( st.m )
                        st.acceptRetry = False
                        Arm( *st )

        #----------------------------------------------------------------- data
        self.ACCEPT_RETRY_MS = 200

        self.m_epfd = -1
        self.m_evfd = -1

        self.m_mapMutex: "std.mutex" = None
        dict m_socks
        dict m_acceptTargets  # accept target fd -> listening socket
        self.m_nextGen = 0

        self.m_retryMutex: "std.mutex" = None
        list > m_retry

        self.m_lifeMutex: "std.mutex" = None
        self.m_nPortRefs = 0
        self.m_poller: "std.thread" = None
        self.m_bStop: "std.atomic<bool>" = None

        self.m_stats: "Stats" = None

    # Never destroyed: sockets may be closed by static destructors after main().
    def GetEngine() -> "Engine":
        s_pEngine = Engine
        return *s_pEngine

    def FillIov(iov, bufs, count, pTotal) -> None:
        iov.resize( count )
        total = 0
        for i in range(0, count):
            iov[i].iov_base = bufs[i].buf
            iov[i].iov_len = bufs[i].len
            total += bufs[i].len
        if pTotal:
            *pTotal = total

#-----------------------------------------------------------------------------
# Public API
#-----------------------------------------------------------------------------
def NtlNetPortCreate() -> "NtlNetPort":
    e = GetEngine()
    if not e.IsValid():
        errno = ENOSYS
        return None
    p = NtlNetPort
    e.AddPortRef()
    return p

def NtlNetPortDestroy(port) -> None:
    if None == port:
        return
    port.dead.store( True, std.memory_order_release )
        std.lock_guard<std.mutex> lock( port.m )
        port.q.clear()
    GetEngine().ReleasePortRef()
    PortRelease( port )

def NtlNetAssociate(s, port, key) -> "int":
    if INVALID_SOCKET == s:
        return EBADF
    if None == port:
        return EINVAL

    fl = fcntl( s, F_GETFL, 0 )
    if fl < 0:
        return errno
    if not ( fl & O_NONBLOCK ) and fcntl( s, F_SETFL, fl | O_NONBLOCK ) < 0:
        return errno

    e = GetEngine()
    replaced: "SockPtr" = None
    st = e.FindOrCreate( s, False, True, replaced )
    if replaced:
        std.lock_guard<std.mutex> lock( replaced.m )
        replaced.closed = True
        e.CancelAll( *replaced )

    std.lock_guard<std.mutex> lock( st.m )
    if st.port != port:
        PortAddRef( port )
        PortRelease( st.port )
        st.port = port
    st.key = key
    e.Arm( *st )  # listening socket with accepts posted before the association
    return 0

def NtlNetRecv(s, ctx, bufs, count) -> "int":
    if INVALID_SOCKET == s:
        return EBADF
    if None == bufs or 0 == count:
        return EINVAL

    e = GetEngine()
    st = e.Find( s )
    if not st:
        return ENOTSOCK  # not associated (or already closed)

    std.lock_guard<std.mutex> lock( st.m )
    if st.closed:
        return EBADF
    if None == st.port:
        return EINVAL
    if st.recv.active:
        return EALREADY  # one outstanding receive per socket (all NtlNetwork needs)

    st.recv.active = True
    st.recv.ctx = ctx
    FillIov( st.recv.iov, bufs, count, None )

    err = 0
    if e.DoRecv( *st, True, err ):
        return err

    e.Arm( *st )
    return 0

def NtlNetSend(s, ctx, bufs, count) -> "int":
    if INVALID_SOCKET == s:
        return EBADF
    if None == bufs:
        return EINVAL

    e = GetEngine()
    st = e.Find( s )
    if not st:
        return ENOTSOCK

    std.lock_guard<std.mutex> lock( st.m )
    if st.closed:
        return EBADF
    if None == st.port:
        return EINVAL
    if st.send.active:
        return EALREADY

    op = st.send
    op.active = True
    op.ctx = ctx
    op.idx = 0
    op.done = 0
    FillIov( op.iov, bufs, count, op.total )

    err = 0
    if e.DoSend( *st, True, err ):
        return err

    e.Arm( *st )
    return 0

def NtlNetAccept(listenSocket, acceptSocket, ctx, addrBuf, localLen, remoteLen) -> "int":
    if INVALID_SOCKET == listenSocket or INVALID_SOCKET == acceptSocket:
        return EBADF
    if None == addrBuf or localLen < len( sockaddr_in ) or remoteLen < len( sockaddr_in ):
        return EINVAL

    fl = fcntl( listenSocket, F_GETFL, 0 )
    if fl < 0:
        return errno
    if not ( fl & O_NONBLOCK ) and fcntl( listenSocket, F_SETFL, fl | O_NONBLOCK ) < 0:
        return errno

    e = GetEngine()
    st = e.FindOrCreate( listenSocket, True, False, None )
    e.SetAcceptTarget( acceptSocket, st )

    std.lock_guard<std.mutex> lock( st.m )
    if st.closed:
        e.EraseAcceptTarget( acceptSocket )
        return EBADF

    op: "AcceptOp" = None
    op.target = acceptSocket
    op.ctx = ctx
    op.addrBuf = addrBuf
    op.localLen = localLen
    op.remoteLen = remoteLen
    st.accepts.push_back( op )

    e.Arm( *st )  # no-op until the listening socket is associated
    return 0

def NtlNetGetAcceptAddrs(addrBuf, localLen, remoteLen, ppLocal, pLocalLen, ppRemote, pRemoteLen) -> None:
    remoteLen
    p = addrBuf
    if ppLocal:
        *ppLocal = p
    if pLocalLen:
        *pLocalLen = len( sockaddr_in )
    if ppRemote:
        *ppRemote = ( p + localLen )
    if pRemoteLen:
        *pRemoteLen = len( sockaddr_in )

def NtlNetOnSocketClose(s) -> None:
    if INVALID_SOCKET == s:
        return

    e = GetEngine()
    SockPtr st, listen
    e.Forget( s, st, listen )

    if st:
        std.lock_guard<std.mutex> lock( st.m )
        st.closed = True
        e.Disarm( *st )
        e.CancelAll( *st )

    # s was waiting in an AcceptEx: take that operation back (closesocket on the
    # accept socket aborts AcceptEx on Windows too).
    if listen:
        std.lock_guard<std.mutex> lock( listen.m )
        for d in :deque<AcceptOp>.iterator it = listen.accepts.begin(); it != listen.accepts.end(); it += 1:
            if it.target == s:
                ctx = it.ctx
                listen.accepts.erase( it )
                NtlNetPortPost( listen.port, listen.key, ctx, 0, ECANCELED )
                break

def NtlNetCloseSocket(s) -> "int":
    if INVALID_SOCKET == s:
        return 0
    NtlNetOnSocketClose( s )
    return close( s )

def NtlNetGetStats(out) -> None:
    if None == out:
        return
    e = GetEngine()
    out.immediateRecv = e.m_stats.immediateRecv.load()
    out.deferredRecv = e.m_stats.deferredRecv.load()
    out.immediateSend = e.m_stats.immediateSend.load()
    out.deferredSend = e.m_stats.deferredSend.load()
    out.accepts = e.m_stats.accepts.load()
    out.cancelled = e.m_stats.cancelled.load()
    out.trackedSockets = e.TrackedCount()
