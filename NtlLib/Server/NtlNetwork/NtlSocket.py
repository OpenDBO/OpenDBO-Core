# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSocket.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSocket.cpp` (632 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSocket.cpp
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Socket Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlSocket import *  # noqa: F403 (it is fine)

import mstcpip  # surely this is on PyPI


# #if defined(_WIN32)  (preprocessor? i barely know her)


#-----------------------------------------------------------------------------------
# static variable
#-----------------------------------------------------------------------------------
LPFN_ACCEPTEX CNtlSocket.m_lpfnAcceptEx = None
LPFN_CONNECTEX CNtlSocket.m_lpfnConnectEx = None
LPFN_DISCONNECTEX CNtlSocket.m_lpfnDisconnectEx = None
LPFN_GETACCEPTEXSOCKADDRS CNtlSocket.m_lpfnGetAcceptExSockAddrs = None
LPFN_TRANSMITFILE CNtlSocket.m_lpfnTransmitFile = None
# #endif
#-----------------------------------------------------------------------------------


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Close()

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def StartUp(self) -> "int":
    wsaData: "WSADATA" = None

    if 0 != WSAStartup( MAKEWORD( 2, 2 ), wsaData ):
        # Winsock DLL 못 찾음
        return WSAGetLastError()

    # Winsock이 2.2를 지원하는지 확인
    if LOBYTE( wsaData.wVersion ) != 2 or HIBYTE( wsaData.wVersion ) != 2:
        WSACleanup()
        return WSAGetLastError()


    # #if defined(_WIN32)
    # Load MS Winsock Extension API
    nResult = LoadExtensionAPI()
    if NTL_SUCCESS != nResult:
        WSACleanup()
        return nResult
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CleanUp(self) -> "int":
    if 0 != WSACleanup():
        return WSAGetLastError()

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# #if defined(_WIN32)
def LoadExtensionAPI(self) -> "int":
    nResult = 0

    # AcceptEx Load
    funcAcceptEx = WSAID_ACCEPTEX
    nResult = LoadExtensionFunction( funcAcceptEx , (LPVOID*) m_lpfnAcceptEx )
    if NTL_SUCCESS != nResult:
        return nResult

    # ConnectEx Load
    funcConnectEx = WSAID_CONNECTEX
    nResult = LoadExtensionFunction( funcConnectEx, (LPVOID*) m_lpfnConnectEx )
    if NTL_SUCCESS != nResult:
        return nResult

    # DisconnectEx
    funcDisconnectEx = WSAID_DISCONNECTEX
    nResult = LoadExtensionFunction( funcDisconnectEx, (LPVOID*) m_lpfnDisconnectEx )
    if NTL_SUCCESS != nResult:
        return nResult

    # GetAcceptExAddr
    funcGetAcceptExAddr = WSAID_GETACCEPTEXSOCKADDRS
    nResult = LoadExtensionFunction( funcGetAcceptExAddr, (LPVOID*) m_lpfnGetAcceptExSockAddrs )
    if NTL_SUCCESS != nResult:
        return nResult

    # TransmitFile
    funcTransmitFile = WSAID_TRANSMITFILE
    nResult = LoadExtensionFunction( funcTransmitFile, (LPVOID*) m_lpfnTransmitFile )
    if NTL_SUCCESS != nResult:
        return nResult

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def LoadExtensionFunction(self, functionID, pFunc) -> "int":
    socket: "CNtlSocket" = None
    if 0 != socket.Create(CNtlSocket.eSOCKET_TCP):
        return WSAGetLastError()

    dwBytes = 0
    nResult = WSAIoctl( socket, SIO_GET_EXTENSION_FUNCTION_POINTER, functionID, len(GUID), pFunc, len(LPVOID), dwBytes, 0, 0)

    if 0 != nResult:
        return WSAGetLastError()

    return NTL_SUCCESS
# #endif // _WIN32


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, nSocketType) -> "int":
    UNREFERENCED_PARAMETER( nSocketType )

    # #if defined(_WIN32)
    m_socket = WSASocket(AF_INET, SOCK_STREAM, IPPROTO_TCP, None, 0, WSA_FLAG_OVERLAPPED)
    # #else
    # Blocking until associated with the network (NtlNetAssociate switches it to non-blocking),
    # like an overlapped Winsock socket used with the synchronous calls (connect, bind, listen).
    m_socket = socket(AF_INET, SOCK_STREAM | SOCK_CLOEXEC, IPPROTO_TCP)
    # #endif

    if INVALID_SOCKET == m_socket:
        return WSAGetLastError()

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Bind(self, rSockAddr) -> "int":
    # #if !defined(_WIN32)
    # Linux: SO_REUSEADDR must be set BEFORE bind to restart a server while old connections are in
    # TIME_WAIT (CNtlAcceptor::Listen sets it after Bind, which only matters on Windows). On Linux it
    # does not allow two live listeners on one port (that is SO_REUSEPORT), so it is safe.
    nReuse = 1
    setsockopt( m_socket, SOL_SOCKET, SO_REUSEADDR, nReuse, len(nReuse) )
    # #endif
    if 0 != bind(m_socket, (struct sockaddr *) rSockAddr, len(struct sockaddr) ):
        return WSAGetLastError()

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Listen(self, nBackLog) -> "int":
    if 0 != listen(m_socket, nBackLog):
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> "int":
    # #if defined(_WIN32)
    if INVALID_SOCKET == m_socket:
        return NTL_SUCCESS
    s = m_socket
    # #else
    # Linux: SOCKET is an int fd (not pointer-sized). Same atomic swap; then the epoll engine cancels
    # the fd's pending operations (what closesocket does to overlapped I/O) before the number is freed.
    s = __atomic_exchange_n( m_socket, INVALID_SOCKET, __ATOMIC_SEQ_CST )
    if INVALID_SOCKET == s:
        return NTL_SUCCESS

    NtlNetOnSocketClose( s )
    # #endif

    if SOCKET_ERROR == closesocket( s ):
        return WSAGetLastError()

    m_socket = INVALID_SOCKET

    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Shutdown(self, how) -> "int":
    if INVALID_SOCKET == m_socket:
        return NTL_SUCCESS

    if SOCKET_ERROR == shutdown( m_socket, how ):
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetPeerName(self, rAddress, rPort) -> "int":
    struct sockaddr_in sockAddr
    # #if defined(_WIN32)
    nSockAddrLen = len(sockAddr)
    # #else
    nSockAddrLen = len(sockAddr)
    # #endif

    if 0 != getpeername(m_socket, (struct sockaddr*) sockAddr, nSockAddrLen):
        return WSAGetLastError()

    rAddress = inet_ntoa( sockAddr.sin_addr )
    rPort = ntohs( sockAddr.sin_port )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalName(self, rAddress, rPort) -> "int":
    struct sockaddr_in sockAddr
    # #if defined(_WIN32)
    nSockAddrLen = len(sockAddr)
    # #else
    nSockAddrLen = len(sockAddr)
    # #endif

    if 0 != getsockname(m_socket, (struct sockaddr*) sockAddr, nSockAddrLen):
        return WSAGetLastError()

    rAddress = inet_ntoa( sockAddr.sin_addr )
    rPort = ntohs( sockAddr.sin_port )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetPeerAddr(self, rAddr) -> "int":
    struct sockaddr_in sockAddr
    # #if defined(_WIN32)
    nSockAddrLen = len(sockAddr)
    # #else
    nSockAddrLen = len(sockAddr)
    # #endif

    if 0 != getpeername(m_socket, (struct sockaddr*) sockAddr, nSockAddrLen):
        return WSAGetLastError()

    rAddr.SetSockAddr( inet_ntoa( sockAddr.sin_addr ), ntohs( sockAddr.sin_port ) )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetLocalAddr(self, rAddr) -> "int":
    struct sockaddr_in sockAddr
    # #if defined(_WIN32)
    nSockAddrLen = len(sockAddr)
    # #else
    nSockAddrLen = len(sockAddr)
    # #endif

    if 0 != getsockname(m_socket, (struct sockaddr*) sockAddr, nSockAddrLen):
        return WSAGetLastError()

    rAddr.SetSockAddr( inet_ntoa( sockAddr.sin_addr ), ntohs( sockAddr.sin_port ) )

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetNonBlocking(self, bActive) -> "int":
    # #if defined(_WIN32)
    i = bActive
    result = ioctlsocket( m_socket, FIONBIO, i )
    # #else
    i = bActive ? 1 : 0
    result = ioctl( m_socket, FIONBIO, i )
    # #endif

    if SOCKET_ERROR == result:
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetReuseAddr(self, bActive) -> "int":
    result = setsockopt( m_socket, SOL_SOCKET, SO_REUSEADDR, (char *)&bActive, len(bActive) )

    if SOCKET_ERROR == result:
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetLinger(self, bActive, wTime) -> "int":
    struct linger so_linger

    so_linger.l_onoff = bActive
    so_linger.l_linger = wTime

    result = setsockopt( m_socket, SOL_SOCKET, SO_LINGER, (char *)&so_linger, len(so_linger) )

    if SOCKET_ERROR == result:
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetTCPNoDelay(self, bActive) -> "int":
    result = setsockopt( m_socket, IPPROTO_TCP, TCP_NODELAY, (char*)&bActive, len(bActive) )

    if SOCKET_ERROR == result:
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetKeepAlive(self, bActive) -> "int":
    result = setsockopt( m_socket, SOL_SOCKET, SO_KEEPALIVE, (char*)&bActive, len(bActive) )

    if SOCKET_ERROR == result:
        return WSAGetLastError()

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetKeepAlive(self, dwKeepAliveTime, dwKeepAliveInterval) -> "int":
    # #if defined(_WIN32)
    keepAlive = [ True, dwKeepAliveTime, dwKeepAliveInterval ]

    dwBytesReturned: "DWORD" = None
    result = WSAIoctl( m_socket, SIO_KEEPALIVE_VALS, keepAlive, len(keepAlive), 0, 0, dwBytesReturned, None, None )

    if SOCKET_ERROR == result:
        return WSAGetLastError()
    # #else
    # Linux: SIO_KEEPALIVE_VALS = SO_KEEPALIVE + TCP_KEEPIDLE / TCP_KEEPINTVL (seconds, at least 1)
    nOn = 1
    nIdle = ( dwKeepAliveTime / 1000 )
    nInterval = ( dwKeepAliveInterval / 1000 )
    if nIdle < 1:
        nIdle = 1
    if nInterval < 1:
        nInterval = 1

    if SOCKET_ERROR == setsockopt( m_socket, SOL_SOCKET, SO_KEEPALIVE, nOn, len(nOn) ) or SOCKET_ERROR == setsockopt( m_socket, IPPROTO_TCP, TCP_KEEPIDLE, nIdle, len(nIdle) ) or SOCKET_ERROR == setsockopt( m_socket, IPPROTO_TCP, TCP_KEEPINTVL, nInterval, len(nInterval) ):
        return WSAGetLastError()
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
#  [1/5/2007 zeroera] : 설명 : Accept가 실제로 일어나지 않으면 클라이언트에 ACK + SYN가 가지 않게되어
# BackLog로 인한 선행 Connect가 일어나지 않는다.
# 일정 시간이내에 Accept가 호출되지 않으면 클라이언트는 TIMEOUT 된다
# performance decrease 가 있었음 : 현재는 윈도우 패치로 수정 됌
#-----------------------------------------------------------------------------------
def SetConditionalAccept(self, bActive) -> "int":
    # #if defined(_WIN32)
    result = setsockopt( m_socket, SOL_SOCKET, SO_CONDITIONAL_ACCEPT, (char*)&bActive, len(bActive) )

    if SOCKET_ERROR == result:
        return WSAGetLastError()
    # #else
    UNREFERENCED_PARAMETER( bActive )  # no conditional accept on Linux (the kernel completes the handshake)
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetCurReadSocketBuffer(self) -> "int":
    # #if defined(_WIN32)
    nRead = 0

    ioctlsocket( m_socket, FIONREAD , nRead )
    # #else
    nRead = 0

    ioctl( m_socket, FIONREAD, nRead )
    # #endif

    return nRead


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Connect(self, sockaddr) -> "int":
    rc = connect(m_socket, (struct sockaddr *)sockaddr, len(struct sockaddr_in))
    if SOCKET_ERROR == rc:
        rc = WSAGetLastError()
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		FuncName	:
#		Desc		:
#		Parameter	:
#		Return		:
#-----------------------------------------------------------------------------------
def SendStream(self, pSendBuffer, nSendSize, bSendOut) -> "int":
    nResult = 0
    bProcess = True
    pBuffer = pSendBuffer

    if bSendOut:
        while bProcess:
            # #if defined(_WIN32)
            nResult = send( m_socket, pBuffer, nSendSize, 0 )
            # #else
            nResult = send( m_socket, pBuffer, nSendSize, MSG_NOSIGNAL )
            # #endif

            if SOCKET_ERROR == nResult:
                bProcess = False
                return SOCKET_ERROR
            elif nResult < nSendSize:
                pBuffer += nResult
                nSendSize -= nResult

                bProcess = True
            else:
                bProcess = False
    else:
        # #if defined(_WIN32)
        nResult = send( m_socket, pBuffer, nSendSize, 0 )
        # #else
        nResult = send( m_socket, pBuffer, nSendSize, MSG_NOSIGNAL )
        # #endif

        if SOCKET_ERROR == nResult:
            return SOCKET_ERROR

    return nResult


#-----------------------------------------------------------------------------------
#		FuncName	:
#		Desc		:
#		Parameter	:
#		Return		:
#-----------------------------------------------------------------------------------
def RecvStream(self, pRecvBuffer, nRecvSize) -> "int":
    return recv( m_socket, pRecvBuffer, nRecvSize, 0 )
