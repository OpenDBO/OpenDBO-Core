# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlSessionList.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlSessionList.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	SessionList.cpp
#
#	Begin		:	2007-01-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlSessionList import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlNetwork import *  # noqa: F403 (it is fine)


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
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Add(self, pSession) -> "bool":
    handle = CNtlSessionListBase._Add(pSession)

    if handle == INVALID_HSESSION:
        return False

    SetSessionHandle(pSession, handle)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Remove(self, pSession) -> "bool":
    handle = CNtlSessionListBase._Remove(pSession)

    if handle == INVALID_HSESSION:
        return False

    SetSessionHandle(pSession, INVALID_HSESSION)

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ValidCheck(self, dwTickTime) -> None:
    CNtlAutoMutex mutex( m_mutex )
    mutex.Lock()

    dwTime = timeGetTime()

    pSession = None
    while True:  # was: for(LISTIT it = m_sessionList.Begin(); it != m_sessionList.End();)  TODO(snake): figure out what this loop does
        pSession = *( m_sessionList.GetPtr( it ) )

        if pSession:
            #((void (__fastcall *)(CNtlConnection *, _QWORD))v9->vfptr[1].GetAliveCheckTime)(v9, dwTime);

            #	if (false == pSession->CheckAuth(dwTime))
            #	{
            #		NTL_PRINT(PRINT_SYSTEM, "The session[%X] closed by unauthorized.", pSession);
            #		pSession->Disconnect(false);
            #	}
            # else
            if False == pSession.ValidCheck( dwTickTime ):
                NTL_PRINT(PRINT_SYSTEM, "The session[%X] should be disconnected due to timeout.", pSession)
                pSession.Disconnect( False )
            elif pSession.PacketLogTime(dwTickTime):
                PacketLog(pSession)

            if True == pSession.IsShutdownable():  #closed connections will be removed here
                pSession.Shutdown()

                m_pNetworkRef.PostNetEventMessage( NETEVENT_CLOSE, pSession )

            if pSession.CanbeDestroy():
                it = m_sessionList.Remove(it)
                m_pNetworkRef.PostNetEventMessage(NETEVENT_DESTROY, pSession)

                continue


        it = m_sessionList.Next( it )
