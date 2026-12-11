# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlNetworkProcessor.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlNetworkProcessor.cpp` (289 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NetworkDispatcher.cpp
#
#	Begin		:	2007-01-04
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlNetworkProcessor import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)

from NtlLog import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
THREAD_CLOSE = (-1)  # thread terminate value
#---------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pNetwork):
    m_hEventIOCP( 0 )
    SetArg( pNetwork)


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
def Create(self) -> "int":
    if None != m_hEventIOCP:
        NTL_PRINT(PRINT_SYSTEM, "(NULL != m_hEventIOCP) m_hEventIOCP = %016x", m_hEventIOCP)

    # #if defined(_WIN32)  (preprocessor? i barely know her)
    m_hEventIOCP = CreateIoCompletionPort(INVALID_HANDLE_VALUE, None, 0, 1)
    if None == m_hEventIOCP:
        return GetLastError()
    # #else
    # Linux: the event queue is a completion port of the epoll engine (NtlPlatformLinuxNet.h)
    m_hEventIOCP = NtlNetPortCreate()
    if None == m_hEventIOCP:
        return errno ? errno : NTL_FAIL
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    if None != m_hEventIOCP:
        # #if defined(_WIN32)
        CloseHandle( m_hEventIOCP )
        # #else
        NtlNetPortDestroy( m_hEventIOCP )
        m_hEventIOCP = None
        # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Run(self) -> None:
    pNetwork = GetArg()
    if None == pNetwork:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == pNetwork)")
        return


    # #if defined(_WIN32)
    bResult = False
    dwBytesTransferred = 0
    netEvent = INVALID_NETEVENT
    pSession = None

    while IsRunnable():
        bResult = GetQueuedCompletionStatus( m_hEventIOCP, dwBytesTransferred, (ULONG_PTR*) netEvent, (LPOVERLAPPED*) pSession, INFINITE )


        if THREAD_CLOSE == netEvent:
            NTL_PRINT( PRINT_SYSTEM,"Thread Close" )
            break

        if False == bResult:
            rc = GetLastError()
            NTL_PRINT( PRINT_SYSTEM, "Dispatcher\tGQCS Failed : Err:%d(%s)", rc, NtlGetErrorMessage(rc) )
            continue

        if None == pSession:
            continue

        ProcessNetEvent(netEvent, pSession)

    # end of while( m_bRunning )
    # #else
    while IsRunnable():
        c: "NtlNetCompletion" = None
        if False == NtlNetPortGet( m_hEventIOCP, c, INFINITE ):
            continue

        if THREAD_CLOSE == c.key:
            NTL_PRINT( PRINT_SYSTEM,"Thread Close" )
            break

        pSession = c.ctx
        if None == pSession:
            continue

        ProcessNetEvent(c.key, pSession)
    # #endif



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ProcessNetEvent(self, netEvent, pSession) -> None:
    match netEvent:
        case NETEVENT_ACCEPT:
            rc = pSession.OnAccept()
            if NTL_SUCCESS != rc:
                pSession.Disconnect(False)
        break

        case NETEVENT_CONNECT:
            rc = pSession.OnConnect()
            if NTL_SUCCESS != rc:
                pSession.Disconnect(False)
        break

        case NETEVENT_CLOSE:
            #static int nCount = 0;
            #NTL_PRINT(PRINT_SYSTEM, "Session[%X] NETEVENT_CLOSE Close Count[%u]", pSession, ++nCount );
            pSession.OnClose()
            pSession.SetDestroy()
        break

        case NETEVENT_RECV:
            rc = pSession.ProcessPacket()

            if rc != NTL_SUCCESS and pSession.IsSetControlFlag(CNtlConnection.CONTROL_FLAG_CHECK_OPCODE):
                pSession.Disconnect(False)
        break

        case NETEVENT_DESTROY:
            RELEASE_SESSION(pSession)
        break

        case _:
            NTL_PRINT(PRINT_SYSTEM, "netEvent is not valid. netEvent = %d", netEvent)
            break


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PostNetEvent(self, wParam, lParam) -> "int":
    if None == m_hEventIOCP:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == m_hEventIOCP)")

    # #if defined(_WIN32)
    if 0 == PostQueuedCompletionStatus( m_hEventIOCP, 0, wParam, lParam ):
        return GetLastError()
    # #else
    if False == NtlNetPortPost( m_hEventIOCP, wParam, lParam, 0, 0 ):
        return NTL_ERR_NET_INVALID_COMPLETE_IO_HANDLE
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SendNetEvent(self, wParam, lParam) -> "int":
    ProcessNetEvent(wParam, lParam)

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> None:
    # #if defined(_WIN32)
    PostQueuedCompletionStatus( m_hEventIOCP, 0, THREAD_CLOSE, None )
    # #else
    NtlNetPortPost( m_hEventIOCP, THREAD_CLOSE, None, 0, 0 )
    # #endif

    CNtlRunObject.Close()
