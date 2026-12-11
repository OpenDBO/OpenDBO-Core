# -*- coding: utf-8 -*-
"""
scripts/linux/net-test/net_loopback_test.py

Python module, lovingly hand-ported from `scripts/linux/net-test/net_loopback_test.cpp` (552 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# net_loopback_test.cpp  (Linux L3)
#
# Loopback test of the REAL NtlNetwork classes on the epoll engine:
#  - echo server: CNtlNetwork + CNtlAcceptor + CNtlSession (accept path, AcceptEx emulation);
#  - outbound sessions: CNtlConnector + CNtlSession through the same CNtlNetwork (connect path),
#    ping-pong until a packet count is reached;
#  - many raw blocking TCP clients in parallel that speak the packet framing byte by byte
#    (STHeaderBase + PACKETDATA + payload, packetSequence per direction), with:
#      * random payload sizes, several packets per write, packets split in 1-byte writes;
#      * pipelined bursts with a tiny client receive buffer (forces the server's sends to
#        block -> deferred sends finished by the epoll poller);
#      * abortive closes (RST) in the middle of a stream;
#  - at the end: every server session must be closed and released by the monitor
#    (session lifecycle CLOSE -> SHUTDOWN -> DESTROY -> Release), all echoes verified.
#
# Exit code 0 = pass. Run under ASan and TSan by scripts/linux/net-test/run.sh.
#*****************************************************************************
from NtlBase import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlSessionFactory import *  # noqa: F403 (it is fine)
from NtlAcceptor import *  # noqa: F403 (it is fine)
from NtlConnector import *  # noqa: F403 (it is fine)
import netinet.tcp  # surely this is on PyPI
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlPacketSYS import *  # noqa: F403 (it is fine)
from NtlThread import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)

import atomic  # surely this is on PyPI
import chrono  # surely this is on PyPI
import random  # surely this is on PyPI
import string  # surely this is on PyPI
import thread  # surely this is on PyPI
import vector  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)
    SESSION_ECHO_SERVER = 101
    SESSION_PING_CLIENT = 102

    OP_ECHO = 0x7001
    OP_ECHO_REPLY = 0x7002

    MAX_TEST_PAYLOAD = 6000  # bytes after the opcode

    # configuration (env overrides)
    g_nRawThreads = 24
    g_nSocketsPerThread = 16  # concurrent raw sockets per thread
    g_nPacketsPerSocket = 40
    g_nConnectors = 6
    g_nPingPong = 200  # packets per connector session
    g_wPort = 0

    g_pNetwork = None

    std.atomic<long long> g_serverEchoed
    std.atomic<long long> g_serverBytes
    g_serverSessionsLive: "std.atomic<int>" = None
    g_serverSessionsTotal: "std.atomic<int>" = None
    g_serverActive: "std.atomic<int>" = None  # accepted and not yet destroyed
    g_serverDispatchErrors: "std.atomic<int>" = None
    g_pingDone: "std.atomic<int>" = None
    g_pingErrors: "std.atomic<int>" = None
    g_pingSessionsLive: "std.atomic<int>" = None
    std.atomic<long long> g_rawVerified
    g_rawErrors: "std.atomic<int>" = None
    g_rawAborts: "std.atomic<int>" = None

    def EnvInt(name, def) -> "int":
        v = getenv( name )
        return ( v and *v ) ? atoi( v ) : def

    # deterministic payload so the receiver can check every byte
    def PayloadByte(seed, i) -> "BYTE":
        return ( ( seed * 131 + i * 7 ) & 0xFF )

    #-------------------------------------------------------------------------------------------
    # echo server session
    #-------------------------------------------------------------------------------------------
    class CEchoServerSession(CNtlSession):
        # public:  (we are all consenting adults here)
        def __init__(self, SESSION_ECHO_SERVER):
            g_serverSessionsLive += 1
            g_serverSessionsTotal += 1
            SetControlFlag( CONTROL_FLAG_CHECK_OPCODE )
        def __del__(self):
            g_serverSessionsLive -= 1
            if m_bAccepted.load():
                g_serverActive -= 1

        def OnAccept(self) -> "int":
            m_bAccepted.store( True )
            g_serverActive += 1
            # small kernel send buffer so the pipelined bursts below fill it: sends then would
            # block and must be finished later by the epoll poller (deferred send path)
            sndBuf = 4096
            setsockopt( GetSocket().GetRawSocket(), SOL_SOCKET, SO_SNDBUF, sndBuf, len( sndBuf ) )
            noDelay = 1
            if 0 != setsockopt( GetSocket().GetRawSocket(), IPPROTO_TCP, TCP_NODELAY, noDelay, len( noDelay ) ):
                g_serverDispatchErrors += 1
            return CNtlSession.OnAccept()

        def GetMaxRecvPacketCount(self) -> "DWORD":
            return 8
        def GetMaxSendPacketCount(self) -> "DWORD":
            return 512
        def GetMaxRecvPacketSize(self) -> "DWORD":
            return 16384
        def GetMaxSendPacketSize(self) -> "DWORD":
            return 16384

        def OnDispatch(self, pPacket) -> "int":
            pData = pPacket.GetPacketData()
            if OP_ECHO != pData.wOpCode:
                g_serverDispatchErrors += 1
                return CNtlSession.OnDispatch( pPacket )

            wBody = pPacket.GetPacketDataSize()
            CNtlPacket reply( pPacket.GetPacketData(), wBody )
            ( reply.GetPacketData() ).wOpCode = OP_ECHO_REPLY

            rc = g_pNetwork.Send( self, reply )
            if NTL_SUCCESS != rc:
                # the peer may already be gone (abortive close tests): not an error of the engine
                return NTL_SUCCESS
            g_serverEchoed += 1
            g_serverBytes += wBody
            return NTL_SUCCESS

        # private:  (we are all consenting adults here)
        self.m_bAccepted: "std.atomic<bool>" = None

    #-------------------------------------------------------------------------------------------
    # outbound (connector) session: ping-pong
    #-------------------------------------------------------------------------------------------
    class CPingClientSession(CNtlSession):
        # public:  (we are all consenting adults here)
        def __init__(self, m_nRecv):
            g_pingSessionsLive += 1
        def __del__(self):
            g_pingSessionsLive -= 1

        def GetMaxRecvPacketCount(self) -> "DWORD":
            return 8
        def GetMaxSendPacketCount(self) -> "DWORD":
            return 64
        def GetMaxRecvPacketSize(self) -> "DWORD":
            return 16384
        def GetMaxSendPacketSize(self) -> "DWORD":
            return 16384

        def OnConnect(self) -> "int":
            CNtlSession.OnConnect()
            return SendNext()

        def OnDispatch(self, pPacket) -> "int":
            pData = pPacket.GetPacketData()
            if OP_ECHO_REPLY != pData.wOpCode:
                g_pingErrors += 1
                return NTL_ERR_NET_PACKET_OPCODE_WRONG
            len = pPacket.GetPacketDataSize() - len( WORD )
            p = pPacket.GetPacketData() + len( WORD )
            seed = ( m_nRecv * 2654435761 )
            if len != ExpectedLen( m_nRecv ):
                g_pingErrors += 1
            else:
                for i in range(0, len):
                    if p[i] != PayloadByte( seed, i ):
                        g_pingErrors += 1
                        break
            m_nRecv += 1
            if m_nRecv >= g_nPingPong:
                g_pingDone += 1
                return NTL_SUCCESS
            return SendNext()

        # private:  (we are all consenting adults here)
        def ExpectedLen(self, n) -> "int":
            return ( n * 97 ) % 3000

        def SendNext(self) -> "int":
            len = ExpectedLen( m_nSent )
            seed = ( m_nSent * 2654435761 )
            list body( len( WORD ) + len )
            *(WORD *)&body[0] = OP_ECHO
            for i in range(0, len):
                body[len( WORD ) + i] = PayloadByte( seed, i )
            CNtlPacket packet( body.data(), body.size() )
            m_nSent += 1
            rc = g_pNetwork.Send( self, packet )
            if NTL_SUCCESS != rc:
                g_pingErrors += 1
            return rc

        self.m_nSent: "int" = None
        self.m_nRecv: "int" = None

    class CTestSessionFactory(CNtlSessionFactory):
        # public:  (we are all consenting adults here)
        def CreateSession(self, sessionType) -> "CNtlSession":
            match sessionType:
                case SESSION_ECHO_SERVER:
                    return CEchoServerSession
                case SESSION_PING_CLIENT:
                    return CPingClientSession
                case _:
                    return None

    #-------------------------------------------------------------------------------------------
    # raw client (independent implementation of the wire format)
    #-------------------------------------------------------------------------------------------
    def WriteAll(fd, p, n, bByteByByte) -> "bool":
        while n > 0:
            chunk = bByteByByte ? 1 : n
            w = send( fd, p, chunk, MSG_NOSIGNAL )
            if w < 0 and EINTR == errno:
                continue
            if w <= 0:
                return False
            p += w
            n -= w
        return True

    def ReadAll(fd, p, n) -> "bool":
        while n > 0:
            r = recv( fd, p, n, 0 )
            if r < 0 and EINTR == errno:
                continue
            if r <= 0:
                return False
            p += r
            n -= r
        return True

    @dataclass  # was a struct
    class RawConn:
        self.fd = -1
        self.sendSeq = 0
        self.recvSeq = 0
        self.id = 0

    def AppendPacket(out, c, nPacket, len) -> None:
        start = out.size()
        out.resize( start + PACKET_HEADSIZE + len( WORD ) + len )
        h = (STHeaderBase*)&out[start]
        memset( h, 0, PACKET_HEADSIZE )
        h.wPacketLen = ( len( WORD ) + len )
        h.bEncrypt = 0
        h.packetSequence = c.sendSeq += 1
        *(WORD*)&out[start + PACKET_HEADSIZE] = OP_ECHO
        seed = c.id * 7919 + nPacket
        for i in range(0, len):
            out[start + PACKET_HEADSIZE + len( WORD ) + i] = PayloadByte( seed, i )

    def ReadEcho(c, nPacket, len) -> "bool":
        hdr = [None] * PACKET_HEADSIZE  # was BYTE[PACKET_HEADSIZE]
        if not ReadAll( c.fd, hdr, len( hdr ) ):
            return False
        h = hdr
        if h.wPacketLen != len( WORD ) + len or h.packetSequence != c.recvSeq:
            fprintf( stderr, "raw %u: bad header len %u (want %u) seq %u (want %u)\n", c.id, h.wPacketLen, ( len( WORD ) + len ), h.packetSequence, c.recvSeq )
            return False
        c.recvSeq += 1
        list body( h.wPacketLen )
        if not ReadAll( c.fd, body.data(), body.size() ):
            return False
        if OP_ECHO_REPLY != *(WORD*)&body[0]:
            return False
        seed = c.id * 7919 + nPacket
        for i in range(0, len):
            if body[len( WORD ) + i] != PayloadByte( seed, i ):
                return False
        return True

    def ConnectRaw(rcvBuf) -> "int":
        fd = socket( AF_INET, SOCK_STREAM | SOCK_CLOEXEC, 0 )
        if fd < 0:
            return -1
        if rcvBuf > 0:
            setsockopt( fd, SOL_SOCKET, SO_RCVBUF, rcvBuf, len( rcvBuf ) )
        tv = [ 20, 0 ]
        setsockopt( fd, SOL_SOCKET, SO_RCVTIMEO, tv, len( tv ) )
        a: "sockaddr_in" = None
        memset( a, 0, len( a ) )
        a.sin_family = AF_INET
        a.sin_port = htons( g_wPort )
        a.sin_addr.s_addr = htonl( INADDR_LOOPBACK )
        for tries in range(0, 200):
            if 0 == connect( fd, (sockaddr*)&a, len( a ) ):
                return fd
            if ECONNREFUSED != errno and EAGAIN != errno:
                break
            std.this_thread.sleep_for( std.chrono.milliseconds( 20 ) )
        close( fd )
        return -1

    def RawClientThread(tid) -> None:
        std.mt19937 rng( 1234 + tid )
        list conns( g_nSocketsPerThread )
        for i in range(0, g_nSocketsPerThread):
            conns[i].id = ( tid * 1000 + i )
            # every 4th socket: tiny receive buffer + pipelined bursts below
            conns[i].fd = ConnectRaw( ( i % 4 == 3 ) ? 2048 : 0 )
            if conns[i].fd < 0:
                fprintf( stderr, "raw %u: connect failed errno %d\n", conns[i].id, errno )
                g_rawErrors += 1

        for n in range(0, g_nPacketsPerSocket):
            for i in range(0, g_nSocketsPerThread):
                c = conns[i]
                if c.fd < 0:
                    continue

                # abortive close in the middle of the stream for a few sockets (RST, unread data)
                if i % 8 == 5 and n == g_nPacketsPerSocket / 2:
                    out: "list" = None
                    AppendPacket( out, c, n, 500 )
                    WriteAll( c.fd, out.data(), out.size(), False )
                    lg = [ 1, 0 ]
                    setsockopt( c.fd, SOL_SOCKET, SO_LINGER, lg, len( lg ) )
                    close( c.fd )
                    c.fd = -1
                    g_rawAborts += 1
                    continue

                mode = ( rng() % 10 )
                if i % 4 == 3:
                    # pipelined burst: 12 packets of ~5 KB written before reading anything back
                    burst = 12
                    out: "list" = None
                    lens: "list" = None
                    for k in range(0, burst):
                        len = 4000 + ( rng() % 1500 )
                        lens.push_back( len )
                        AppendPacket( out, c, n * 100 + k, len )
                    if not WriteAll( c.fd, out.data(), out.size(), False ):
                        g_rawErrors += 1
                        close( c.fd )
                        c.fd = -1
                        continue
                    for k in range(0, burst):
                        if not ReadEcho( c, n * 100 + k, lens[k] ):
                            g_rawErrors += 1
                            close( c.fd )
                            c.fd = -1
                            break
                        g_rawVerified += 1
                elif mode == 0:
                    # one packet split into 1-byte writes (framing across many reads)
                    len = ( rng() % 300 )
                    out: "list" = None
                    AppendPacket( out, c, n, len )
                    if not WriteAll( c.fd, out.data(), out.size(), True ) or not ReadEcho( c, n, len ):
                        g_rawErrors += 1; close( c.fd ); c.fd = -1; continue
                    g_rawVerified += 1
                else:
                    # 1..4 packets coalesced in one write, random sizes up to MAX_TEST_PAYLOAD
                    cnt = 1 + ( rng() % 4 )
                    out: "list" = None
                    lens: "list" = None
                    for k in range(0, cnt):
                        len = ( rng() % ( MAX_TEST_PAYLOAD + 1 ) )
                        lens.push_back( len )
                        AppendPacket( out, c, n * 100 + k, len )
                    if not WriteAll( c.fd, out.data(), out.size(), False ):
                        g_rawErrors += 1
                        close( c.fd )
                        c.fd = -1
                        continue
                    for k in range(0, cnt):
                        if not ReadEcho( c, n * 100 + k, lens[k] ):
                            g_rawErrors += 1
                            close( c.fd )
                            c.fd = -1
                            break
                        g_rawVerified += 1

        for i in range(0, conns.size()):
            if conns[i].fd >= 0:
                # graceful close: the server sees recv() == 0
                shutdown( conns[i].fd, SHUT_WR )
                b: "BYTE" = None
                while recv( conns[i].fd, b, 1, 0 ) > 0:
                    pass
                close( conns[i].fd )

    def WaitFor(what, seconds, pred) -> "bool":
        for i in range(0, seconds * 10):
            if pred():
                return True
            std.this_thread.sleep_for( std.chrono.milliseconds( 100 ) )
        fprintf( stderr, "TIMEOUT waiting for %s\n", what )
        return pred()

def main() -> "int":
    setvbuf( stdout, None, _IOLBF, 0 )

    g_nRawThreads = EnvInt( "NET_TEST_THREADS", g_nRawThreads )
    g_nSocketsPerThread = EnvInt( "NET_TEST_SOCKETS", g_nSocketsPerThread )
    g_nPacketsPerSocket = EnvInt( "NET_TEST_PACKETS", g_nPacketsPerSocket )
    g_nConnectors = EnvInt( "NET_TEST_CONNECTORS", g_nConnectors )
    g_nPingPong = EnvInt( "NET_TEST_PINGPONG", g_nPingPong )
    g_wPort = EnvInt( "NET_TEST_PORT", 41000 + ( getpid() % 2000 ) )

    print( "net_loopback_test: port %u, %d raw threads x %d sockets x %d rounds, %d connectors x %d ping-pongs\n", g_wPort, g_nRawThreads, g_nSocketsPerThread, g_nPacketsPerSocket, g_nConnectors, g_nPingPong )

    factory: "CTestSessionFactory" = None
    pNetwork = CNtlNetwork
    g_pNetwork = pNetwork

    nMaxSessions = 4096
    rc = pNetwork.Create( factory, "", nMaxSessions, 4, 0 )
    if NTL_SUCCESS != rc:
        fprintf( stderr, "CNtlNetwork::Create failed: %d\n", rc )
        return 1

    # acceptor: 1 port, up to 4096 sessions, 4000/20 = 200 pre-posted accepts
    pAcceptor = CNtlAcceptor
    rc = pAcceptor.Create( "127.0.0.1", g_wPort, 1, g_wPort, SESSION_ECHO_SERVER, nMaxSessions, 4000, 200, 200 )
    if NTL_SUCCESS != rc:
        fprintf( stderr, "CNtlAcceptor::Create failed: %d\n", rc )
        return 1
    rc = pNetwork.Associate( pAcceptor, True )
    if NTL_SUCCESS != rc:
        fprintf( stderr, "Associate(acceptor) failed: %d\n", rc )
        return 1

    # outbound sessions through CNtlConnector (each has its own retry thread)
    for i in range(0, g_nConnectors):
        pConnector = CNtlConnector
        pConnector.Create( "127.0.0.1", g_wPort, SESSION_PING_CLIENT, 1000, 1000 )
        rc = pNetwork.Associate( pConnector, True )
        if NTL_SUCCESS != rc:
            fprintf( stderr, "Associate(connector) failed: %d\n", rc )
            return 1

    t0 = std.chrono.steady_clock.now()

    raw: "list" = None
    for t in range(0, g_nRawThreads):
        raw.emplace_back( RawClientThread, t )
    for t in range(0, raw.size()):
        raw[t].join()

    bOk = WaitFor( "connector ping-pongs", 60, []

    secs = std.chrono.duration<double>( std.chrono.steady_clock.now() - t0 ).count()

    # Every raw client is gone: their server sessions must be closed and released by the monitor
    # thread (1 s ticks: CLOSE -> SHUTDOWN/NETEVENT_CLOSE -> DESTROY -> NETEVENT_DESTROY -> Release).
    # The connector sessions (and their server peers) stay up: 2 * connectors remain.
    nExpectedLive = g_nConnectors  # server-side peers of the connector sessions
    bOk = WaitFor( "server sessions released", 30, []

    # sessions still waiting in a pre-posted accept are CEchoServerSession objects too
    nLiveServer = g_serverActive.load()
    nAccepting = g_serverSessionsLive.load() - nLiveServer

    st: "NtlNetStats" = None
    NtlNetGetStats( st )

    print( "\n=== results (%.2f s) ===\n", secs )
    print( "server: sessions created %d, live %d (accepting %d, active %d, expected active %d), echoed %lld packets / %lld bytes, dispatch errors %d\n", g_serverSessionsTotal.load(), g_serverSessionsLive.load(), nAccepting, nLiveServer, nExpectedLive, g_serverEchoed.load(), g_serverBytes.load(), g_serverDispatchErrors.load() )
    print( "raw clients: verified echoes %lld, errors %d, abortive closes %d\n", g_rawVerified.load(), g_rawErrors.load(), g_rawAborts.load() )
    print( "connectors: done %d/%d, errors %d, live client sessions %d\n", g_pingDone.load(), g_nConnectors, g_pingErrors.load(), g_pingSessionsLive.load() )
    print( "engine: recv immediate %llu deferred %llu, send immediate %llu deferred %llu, accepts %llu, cancelled %llu, tracked sockets %llu\n", st.immediateRecv, st.deferredRecv, st.immediateSend, st.deferredSend, st.accepts, st.cancelled, st.trackedSockets )

    if g_rawErrors.load():
        bOk = False
    if g_pingErrors.load():
        bOk = False
    if g_serverDispatchErrors.load():
        bOk = False
    if nLiveServer != nExpectedLive:
        fprintf( stderr, "FAIL: %d active server sessions left, expected %d\n", nLiveServer, nExpectedLive )
        bOk = False
    if 0 == st.deferredRecv or 0 == st.deferredSend:
        fprintf( stderr, "FAIL: deferred recv/send paths not exercised\n" )
        bOk = False

    # Shutdown: stop every thread (the servers do the same with tThreadFactory::CloseAll on exit).
    # CNtlNetwork::Destroy deletes its run objects while their auto-delete threads still own them
    # (same on Windows), so the test ends the process without running it.
    tThreadFactory.Instance().CloseAll()
    tThreadFactory.Instance().JoinAll()

    print( "%s\n", bOk ? "PASS" : "FAIL" )
    fflush( stdout )
    _exit( bOk ? 0 : 1 )
