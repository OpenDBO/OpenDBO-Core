# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlAcceptor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlAcceptor.h` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlAcceptor.h
#
#	Begin		:	2005-12-13
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Network 접속을 받아들이는 Acceptor 클래스
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from NtlIOCP import *  # noqa: F403 (it is fine)
from NtlSocket import *  # noqa: F403 (it is fine)
from NtlSockAddr import *  # noqa: F403 (it is fine)

from NtlMutex import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)

CNtlAcceptingSessionList = object  # forward declaration (python: "what is a forward declaration")
CNtlNetwork = object  # forward declaration (python: "what is a forward declaration")
CNtlConnection = object  # forward declaration (python: "what is a forward declaration")
CAcceptorThread = object  # forward declaration (python: "what is a forward declaration")  # declared before CNtlAcceptor names it as a friend (gcc/clang need it, MSVC accepts both)
class CNtlAcceptor:
    # friend class CAcceptorThread  (python has no friends)

    self.c_CheckTime = 3600

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)


    def Create(self, lpszAddr, nBasePort, nRange, nSelectedPort, sessionType, nMaxAcceptCount, nPostAcceptCount, nMinAcceptCount, nCreateAcceptCount) -> "int": ...

    def ChangeListenPort(self, sDestPort) -> None: ...

    def Destroy(self) -> None: ...


    # public:  (we are all consenting adults here)

    def OnAssociated(self, pNetwork) -> "int": ...

    def OnAccepted(self, pConnection) -> None: ...

    def OnDisconnected(self, bConnected) -> None: ...


    # public:  (we are all consenting adults here)

    def IncreaseCurAcceptingCount(self) -> None: ...

    def DecreaseCurAcceptingCount(self) -> None: ...

    def IncreaseCurAcceptedCount(self) -> None: ...

    def DecreaseCurAcceptedCount(self) -> None: ...

    def GetReserveAcceptCount(self) -> "int": ...

    def GetListenSocketSize(self) -> "short":
        return m_nListenSocketSize

    #GetSelectSocketIdx

    def GetSessionType(self) -> "SESSIONTYPE":
        return m_sessionType


    # public:  (we are all consenting adults here)

    def GetListenSocket(self) -> "CNtlSocket":
        return m_pArrListenSocket[m_idxSelectedSocket]

    def GetListenSocketByIdx(self, nIdx) -> "CNtlSocket":
        return m_pArrListenSocket[nIdx]

    def GetListenAddr(self) -> "CNtlSockAddr":
        return m_listenAddr

    def GetListenIP(self) -> "char":
        return m_listenAddr.GetDottedAddr()

    def GetListenPort(self) -> "WORD":
        return m_listenAddr.GetPort()

    def GetTotalAcceptCount(self) -> "DWORD":
        return m_dwTotalAcceptCount


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Listen(self) -> "int": ...

    def CreateThread(self) -> "int": ...

    def ReserveAccept(self, nReserveCount) -> "int": ...




    # private:  (we are all consenting adults here)

    self.m_pNetwork: "CNtlNetwork" = None

    self.m_listenAddr: "CNtlSockAddr" = None

    self.m_sessionType: "SESSIONTYPE" = None


    # public:  (we are all consenting adults here)

    self.m_pArrListenSocket: "CNtlSocket" = None

    self.m_nListenSocketSize: "short" = None
    self.m_idxSelectedSocket: "short" = None
    self.m_nPortBase: "short" = None

    self.m_BitFlagManager: "CNtlBitFlagManager" = None
    self.m_pAcceptingSessionList: "CNtlAcceptingSessionList" = None

    self.m_nMaxAcceptCount: "int" = None  # Acceptor에서 동시에 Accept 할 수 있는 최대 개수

    self.m_nMinAcceptCount: "int" = None  # 이 개수 보다 CurAcceptCount가 적으면 PostAcceptCount만큼 Accept시킨다

    self.m_nPostAcceptCount: "int" = None  # Accept를 Reserve하는 개수

    self.m_nCreateAcceptCount: "int" = None  # 최초 생성시 Accept를 Reserve하는 개수


    self.m_nAcceptingCount: "int" = None  # 현재 Accept하고 있는 개수

    self.m_nAcceptedCount: "int" = None  # 현재 Accept된 개수

    self.m_dwTotalAcceptCount: "DWORD" = None


    # private:  (we are all consenting adults here)

    self.m_pThread: "CAcceptorThread" = None

    self.m_mutex: "CNtlMutex" = None



#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
def IncreaseCurAcceptingCount(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_nAcceptingCount += 1


def DecreaseCurAcceptingCount(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_nAcceptingCount -= 1


def IncreaseCurAcceptedCount(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_nAcceptedCount += 1


def DecreaseCurAcceptedCount(self) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    m_nAcceptedCount -= 1


def OnDisconnected(self, bConnected) -> None:
    if bConnected:
        DecreaseCurAcceptedCount()
    else:
        DecreaseCurAcceptingCount()

#-----------------------------------------------------------------------------------
