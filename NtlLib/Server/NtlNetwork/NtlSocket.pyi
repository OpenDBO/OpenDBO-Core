# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSocket.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSocket.h` (308 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSocket.h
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

# pragma once: Python only imports a module once, so this is now a feature

import mswsock  # surely this is on PyPI
from NtlSockAddr import *  # noqa: F403 (it is fine)
from NtlString import *  # noqa: F403 (it is fine)

class CNtlSocket:
    # public:  (we are all consenting adults here)
    class AnonymousEnum8011(IntEnum):
        eSOCKET_TCP = 0
        eSOCKET_UDP = auto()

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def StartUp(self) -> "int": ...

    def CleanUp(self) -> "int": ...


    # #if defined(_WIN32)  (preprocessor? i barely know her)
    # protected:  (we are all consenting adults here)

    def LoadExtensionAPI(self) -> "int": ...

    def LoadExtensionFunction(self, functionID, pFunc) -> "int": ...
    # #endif


    # public:  (we are all consenting adults here)

    def Create(self, nSocketType=0) -> "int": ...

    def Bind(self, rSockAddr) -> "int": ...

    def Listen(self, nBackLog=SOMAXCONN) -> "int": ...

    def Close(self) -> "int": ...

    def Shutdown(self, how) -> "int": ...

    def Connect(self, sockaddr) -> "int": ...

    def SendStream(self, pSendBuffer, nSendSize, bSendOut) -> "int": ...

    def RecvStream(self, pRecvBuffer, nRecvSize) -> "int": ...


    def AcceptEx(self, rAcceptSocket, lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, lpdwBytesReceived, lpOverlapped) -> "int": ...

    def ConnectEx(self, name, namelen, lpSendBuffer, dwSendDataLength, lpdwBytesSent, lpOverlapped) -> "int": ...

    def DisconnectEx(self, lpOverlapped, dwFlags, reserved) -> "int": ...

    def GetAcceptExSockaddrs(self, lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, LocalSockaddr, LocalSockaddrLength, RemoteSockaddr, RemoteSockaddrLength) -> None: ...

    def RecvEx(self, lpBuffers, dwBufferCount, lpNumberOfBytesRecvd, lpFlags, lpOverlapped) -> "int": ...

    def SendEx(self, lpBuffers, dwBufferCount, lpNumberOfBytesSent, dwFlags, lpOverlapped) -> "int": ...



    def Attach(self, socket) -> None:
        m_socket = socket

    def Detach(self) -> None:
        m_socket = INVALID_SOCKET


    def GetPeerName(self, rAddress, rPort) -> "int": ...

    def GetLocalName(self, rAddress, rPort) -> "int": ...

    def GetPeerAddr(self, rAddr) -> "int": ...

    def GetLocalAddr(self, rAddr) -> "int": ...


    def GetRawSocket(self) -> "SOCKET":
        return m_socket

    def IsCreated(self) -> "bool":
        return INVALID_SOCKET != m_socket


    operator SOCKET()

    self.operator = (const CNtlSocket & rhs)


    # public:  (we are all consenting adults here)

    def SetOption(self, dwSockOption) -> "int": ...

    def SetNonBlocking(self, bActive) -> "int": ...

    def SetReuseAddr(self, bActive) -> "int": ...

    def SetLinger(self, bActive, wTime) -> "int": ...

    def SetTCPNoDelay(self, bActive) -> "int": ...

    def SetKeepAlive(self, bActive) -> "int": ...

    def SetKeepAlive(self, dwKeepAliveTime, dwKeepAliveInterval) -> "int": ...

    def SetConditionalAccept(self, bActive) -> "int": ...

    def GetCurReadSocketBuffer(self) -> "int": ...




    # protected:  (we are all consenting adults here)


    self.m_socket: "SOCKET" = None

    # #if defined(_WIN32)
    self.m_lpfnAcceptEx: "LPFN_ACCEPTEX" = None

    self.m_lpfnConnectEx: "LPFN_CONNECTEX" = None

    self.m_lpfnDisconnectEx: "LPFN_DISCONNECTEX" = None

    self.m_lpfnGetAcceptExSockAddrs: "LPFN_GETACCEPTEXSOCKADDRS" = None

    self.m_lpfnTransmitFile: "LPFN_TRANSMITFILE" = None
    # #endif



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def AcceptEx(self, rAcceptSocket, lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, lpdwBytesReceived, lpOverlapped) -> "int":
    # #if !defined(_WIN32)
    # Linux: epoll engine (NtlPlatformLinuxNet.h). Only dwReceiveDataLength = 0 is used by the server.
    UNREFERENCED_PARAMETER( lpdwBytesReceived )
    if 0 != dwReceiveDataLength:
        return WSAEOPNOTSUPP
    return NtlNetAccept( m_socket, rAcceptSocket.GetRawSocket(), lpOverlapped, lpOutputBuffer, dwLocalAddressLength, dwRemoteAddressLength )
    # #else
    if not m_lpfnAcceptEx( m_socket, rAcceptSocket.GetRawSocket(), lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, lpdwBytesReceived, lpOverlapped ):
        rc = WSAGetLastError()
        if ERROR_IO_PENDING != rc:
            return rc

    return NTL_SUCCESS
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ConnectEx(self, name, namelen, lpSendBuffer, dwSendDataLength, lpdwBytesSent, lpOverlapped) -> "int":
    # #if !defined(_WIN32)
    # Linux: not used by the server (CNtlConnection::PostConnect connects synchronously).
    UNREFERENCED_PARAMETER( name ); UNREFERENCED_PARAMETER( namelen ); UNREFERENCED_PARAMETER( lpSendBuffer )
    UNREFERENCED_PARAMETER( dwSendDataLength ); UNREFERENCED_PARAMETER( lpdwBytesSent ); UNREFERENCED_PARAMETER( lpOverlapped )
    return WSAEOPNOTSUPP
    # #else
    if not m_lpfnConnectEx( m_socket, name, namelen, lpSendBuffer, dwSendDataLength, lpdwBytesSent, lpOverlapped ):
        rc = WSAGetLastError()
        if ERROR_IO_PENDING != rc:
            return rc

    return NTL_SUCCESS
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def DisconnectEx(self, lpOverlapped, dwFlags, reserved) -> "int":
    # #if !defined(_WIN32)
    # Linux: not used by the server (sockets are not reused after a disconnect).
    UNREFERENCED_PARAMETER( lpOverlapped ); UNREFERENCED_PARAMETER( dwFlags ); UNREFERENCED_PARAMETER( reserved )
    return WSAEOPNOTSUPP
    # #else
    if not m_lpfnDisconnectEx( m_socket, lpOverlapped, dwFlags, reserved):
        rc = WSAGetLastError()
        if ERROR_IO_PENDING != rc:
            return rc

    return NTL_SUCCESS
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetAcceptExSockaddrs(self, lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, LocalSockaddr, LocalSockaddrLength, RemoteSockaddr, RemoteSockaddrLength) -> None:
    # #if !defined(_WIN32)
    UNREFERENCED_PARAMETER( dwReceiveDataLength )
    NtlNetGetAcceptAddrs(lpOutputBuffer, dwLocalAddressLength, dwRemoteAddressLength, LocalSockaddr, LocalSockaddrLength, RemoteSockaddr, RemoteSockaddrLength)
    # #else
    m_lpfnGetAcceptExSockAddrs(lpOutputBuffer, dwReceiveDataLength, dwLocalAddressLength, dwRemoteAddressLength, LocalSockaddr, LocalSockaddrLength, RemoteSockaddr, RemoteSockaddrLength)
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RecvEx(self, lpBuffers, dwBufferCount, lpNumberOfBytesRecvd, lpFlags, lpOverlapped) -> "int":
    # #if !defined(_WIN32)
    # Linux: overlapped receive on the epoll engine; the completion reaches the IOCP worker threads.
    UNREFERENCED_PARAMETER( lpNumberOfBytesRecvd ); UNREFERENCED_PARAMETER( lpFlags )
    return NtlNetRecv( m_socket, lpOverlapped, lpBuffers, dwBufferCount )
    # #else
    if 0 != .WSARecv( m_socket, lpBuffers, dwBufferCount, lpNumberOfBytesRecvd, lpFlags, lpOverlapped, None):
        rc = WSAGetLastError()
        if ERROR_IO_PENDING != rc:
            return rc

    return NTL_SUCCESS
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SendEx(self, lpBuffers, dwBufferCount, lpNumberOfBytesSent, dwFlags, lpOverlapped) -> "int":
    # #if !defined(_WIN32)
    # Linux: overlapped send on the epoll engine; completes when every byte is written.
    UNREFERENCED_PARAMETER( lpNumberOfBytesSent ); UNREFERENCED_PARAMETER( dwFlags )
    return NtlNetSend( m_socket, lpOverlapped, lpBuffers, dwBufferCount )
    # #else
    if 0 != .WSASend( m_socket, lpBuffers, dwBufferCount, lpNumberOfBytesSent, dwFlags, lpOverlapped, None):
        rc = WSAGetLastError()
        if ERROR_IO_PENDING != rc:
            return rc

    return NTL_SUCCESS
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
inline CNtlSocket & CNtlSocket.operator=(const CNtlSocket & rhs)
    m_socket = rhs.m_socket
    return *self
