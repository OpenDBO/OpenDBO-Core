# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionListBase.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionListBase.cpp` (293 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSessionListBase.cpp
#
#	Begin		:	25 OCT 17
#
#	Copyright	:	DBO GLOBAL
#
#	Author		:	Daneos
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlSessionListBase import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)

from NtlLog import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, pNetwork, nSessionSize, nExtraSize) -> "int":
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    if False == m_sessionList.Create(nSessionSize, nExtraSize):
        return NTL_FAIL

    m_pNetworkRef = pNetwork


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pNetworkRef = None


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Find(self, pos) -> "CNtlSession":
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    ppSession = m_sessionList.GetPtr(pos)
    if None == ppSession:
        return None

    return *ppSession


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def _Add(self, pSession) -> "HSESSION":
    if None == pSession:
        NTL_PRINT(PRINT_SYSTEM, "NULL == pSession")
        return INVALID_HSESSION

    if INVALID_HSESSION != pSession.GetHandle():
        NTL_PRINT(PRINT_SYSTEM, "INVALID_HSESSION != pSession->GetHandle(), pSession->GetHandle() = %u", pSession.GetHandle())
        return INVALID_HSESSION


    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    it = m_sessionList.Insert(pSession)
    if it == m_sessionList.End():
        return INVALID_HSESSION

    return it


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def _Remove(self, pSession) -> "HSESSION":
    if None == pSession:
        NTL_PRINT(PRINT_SYSTEM, "NULL == pSession")
        return INVALID_HSESSION

    if INVALID_HSESSION == pSession.GetHandle():
        return INVALID_HSESSION


    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    m_sessionList.Remove(pSession.GetHandle())

    return 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def _Remove(self, hSession) -> "HSESSION":
    if INVALID_HSESSION == hSession:
        return INVALID_HSESSION


    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    m_sessionList.Remove(hSession)

    return 0


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetCurCount(self) -> "int":
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    return m_sessionList.GetSize()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetMaxCount(self) -> "int":
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    return m_sessionList.GetMaxSize()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PacketLog(self, pSession) -> None:
    pass  # TODO(snake): port the rest of this
    #pSession->PacketLog();


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetSessionHandle(self, pSession, hSession) -> None:
    pSession.m_hSession = hSession


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetAcceptingSessionHandle(self, pSession, hSession) -> None:
    pSession.m_hAcceptingSession = hSession


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ValidCheck(self, dwTickTime) -> None:
    CNtlAutoMutex mutex(m_mutex)
    mutex.Lock()

    pSession = None
    while True:  # was: for(LISTIT it = m_sessionList.Begin(); it != m_sessionList.End();)  TODO(snake): figure out what this loop does
        pSession = *(m_sessionList.GetPtr(it))

        if pSession:
            #	if (false == pSession->CheckAuth(dwTime))
            #	{
            #		NTL_PRINT(PRINT_SYSTEM, "The session[%X] closed by unauthorized.", pSession);
            #		pSession->Disconnect(false);
            #	}
            # else
            if False == pSession.ValidCheck(dwTickTime):
                NTL_PRINT(PRINT_SYSTEM, "The session[%X] should be disconnected due to timeout.", pSession)
                pSession.Disconnect(False)
            elif pSession.PacketLogTime(dwTickTime):
                PacketLog(pSession)

            if True == pSession.IsShutdownable():  #closed connections will be removed here
                pSession.Shutdown()

                m_pNetworkRef.PostNetEventMessage(NETEVENT_CLOSE, pSession)

            if pSession.CanbeDestroy():
                it = m_sessionList.Remove(it)
                m_pNetworkRef.PostNetEventMessage(NETEVENT_DESTROY, pSession)

                continue


        it = m_sessionList.Next(it)
