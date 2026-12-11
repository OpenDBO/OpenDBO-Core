# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlNetwork.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlNetwork.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlNetwork.h
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	네트워크 메인 클래스
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from NtlIOCP import *  # noqa: F403 (it is fine)
from NtlSessionList import *  # noqa: F403 (it is fine)

import map  # surely this is on PyPI


#---------------------------------------------------------------------------------------
#	NETWORK EVENT
#---------------------------------------------------------------------------------------
class eNETEVENT(IntEnum):
    NETEVENT_ACCEPT = 1
    NETEVENT_CONNECT = auto()
    NETEVENT_CLOSE = auto()
    NETEVENT_RECV = auto()
    NETEVENT_REMOVE_ACCEPTING = auto()
    NETEVENT_DESTROY = auto()

    INVALID_NETEVENT = auto()
    NETEVENT_COUNT = auto()
#---------------------------------------------------------------------------------------



CNtlConnection = object  # forward declaration (python: "what is a forward declaration")
CNtlSession = object  # forward declaration (python: "what is a forward declaration")
CNtlAcceptor = object  # forward declaration (python: "what is a forward declaration")
CNtlConnector = object  # forward declaration (python: "what is a forward declaration")
CNtlSessionFactory = object  # forward declaration (python: "what is a forward declaration")
CNtlNetworkMonitor = object  # forward declaration (python: "what is a forward declaration")
CNtlNetworkProcessor = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")


class CNtlNetwork:
    # friend class CNtlNetworkMonitor  (python has no friends)
    # friend class CNtlNetworkProcessor  (python has no friends)

    CNtlAcceptorList = std.multimap<SESSIONTYPE, CNtlAcceptor>
    CNtlConnectorList = std.multimap<SESSIONTYPE, CNtlConnector>


    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, pFactory, pszEncryptionKeyFileDirectory, nSessionSize, nCreateThreads=0, nConcurrentThreads=0, bDirectProcess=False) -> "int": ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def Associate(self, pConnection, bAssociate) -> "int": ...

    def Associate(self, pAcceptor, bAssociate) -> "int": ...

    def Associate(self, pConnector, bAssociate) -> "int": ...

    def Send(self, hSession, pPacket) -> "int": ...

    def Send(self, pSession, pPacket) -> "int": ...

    def Post(self, pSession, pPacket) -> "int": ...

    def PostNetEventMessage(self, wParam, lParam) -> "int": ...

    def PostIocpEventMessage(self, wParam, lParam) -> "int": ...

    # public:  (we are all consenting adults here)

    def GetSessionList(self) -> "CNtlSessionList":
        return m_pSessionList

    def GetSessionFactory(self) -> "CNtlSessionFactory":
        return m_pSessionFactoryRef

    def GetAcceptor(self, sessionType, lpszAddr, wPort) -> "CNtlAcceptor": ...

    def GetConnector(self, sessionType, lpszAddr, wPort) -> "CNtlConnector": ...


    # public:  (we are all consenting adults here)

    def RegisterBlockedIp(self, nBlockedIp, dwAdditionTime=0) -> "bool": ...

    def UnregisterBlockedIp(self, nBlockedIp) -> None: ...

    def IsBlockedIp(self, nBlockedIp) -> "bool": ...

    def UpdateBlockedIp(self, dwTickDiff) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def StartUp(self) -> "int": ...

    def Shutdown(self) -> "int": ...

    def CreateMonitorThread(self) -> "int": ...

    def CreateDispatcherThread(self) -> "int": ...

    def CreateConnectorThread(self) -> "int": ...


    # private:  (we are all consenting adults here)

    self.BLOCKING_IP_INTERVAL_IN_MILLISECS = 30000  #ips stay banned for 30 seconds


    # private:  (we are all consenting adults here)

    self.m_bIsStartUpCalled: "bool" = None

    self.m_iocp: "CNtlIocp" = None

    self.m_pSessionList: "CNtlSessionList" = None

    self.m_pAcceptorList: "CNtlAcceptorList" = None

    self.m_pConnectorList: "CNtlConnectorList" = None

    self.m_pSessionFactoryRef: "CNtlSessionFactory" = None

    self.m_pNetworkMonitor: "CNtlNetworkMonitor" = None

    self.m_pNetworkProcessor: "CNtlNetworkProcessor" = None

    self.m_bDirectProcess: "bool" = None

    dict m_mapBlockedIp  #uint = IP, DWORD = duration

    self.m_blockedIpMutex: "CNtlMutex" = None
