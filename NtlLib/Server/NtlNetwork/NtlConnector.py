# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlConnector.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlConnector.cpp` (295 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlConnector.cpp
#
#	Begin		:	2005-12-14
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Connector Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlConnector import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)
from NtlSessionFactory import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from Utils import *  # noqa: F403 (it is fine)


#---------------------------------------------------------------------------------------
# Network Monitor Thread class ( Network 클래스 내부용 )
#---------------------------------------------------------------------------------------
class CConnectorThread(CNtlRunObject):
    # public:  (we are all consenting adults here)

    def __init__(self, pConnector):
        SetArg( pConnector )

    def Run(self) -> None:
        pConnector = GetArg()

        while IsRunnable():
            if True == InterlockedCompareExchange( (LONG*)& pConnector.m_bConnected, True, True ):
                Wait( pConnector.m_dwProcessTime )
            else:
                NTL_PRINT(PRINT_SYSTEM, "%s Connector Try Connect", GetName())

                rc = pConnector.DoConnect()
                if NTL_SUCCESS != rc:
                    NTL_PRINT(PRINT_SYSTEM, "%s Connector Connect Fail :%d[%s]", GetName(), rc, NtlGetErrorMessage(rc))
                    Wait( pConnector.m_dwRetryTime )
                else:
                    NTL_PRINT(PRINT_SYSTEM, "%s Connector Connect Success", GetName() )

        # end of while( IsRunnable() )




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
def Init(self) -> None:
    m_pNetwork = None

    m_pThread = None

    m_dwNextTry = 0

    m_dwRetryTime = 0

    m_dwProcessTime = 0

    m_dwTotalConnectCount = 0

    m_bConnected = False


def CreateOneTry(self, lpszConnectAddr, wConnectPort, sessionType) -> "int":
    return Create(lpszConnectAddr, wConnectPort, sessionType, 0, 0)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, lpszConnectAddr, wConnectPort, sessionType, dwRetryTime=1000 */, dwProcessTime=1000 */) -> "int":
    m_connectAddr.SetSockAddr(lpszConnectAddr, htons(wConnectPort))

    m_sessionType = sessionType

    m_dwProcessTime = dwProcessTime

    m_dwRetryTime = dwRetryTime


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetSessionHandle(self, rSession) -> None:
    if m_pSession == None:
        rSession = INVALID_HSESSION
        return

    rSession = m_pSession.GetSocket().GetRawSocket()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateThread(self) -> "int":
    strName: "CNtlString" = None
    strName.Format("ConnectorThread [%s:%u] Type[%u]", m_connectAddr.GetDottedAddr(), m_connectAddr.GetPort(), m_sessionType)

    m_pThread = CConnectorThread( self )
    if None == m_pThread:
        NTL_PRINT(PRINT_SYSTEM, "\"new CConnectorThread( this )\" failed.")
        return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

    pThread = tThreadFactory.Instance().CreateThread( m_pThread, strName.c_str(), True )
    if None == pThread:
        NTL_PRINT(PRINT_SYSTEM, "CNtlThreadFactory::CreateThread( m_pThread, strName, false ) failed.(NULL == pThread)")
        SAFE_DELETE( m_pThread )
        return NTL_ERR_NET_THREAD_CREATE_FAIL


    pThread.Start()


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateThreadEx(self) -> "int":
    tConnectorThreadEx.Instance().AddConnector(self)

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def DoConnect(self) -> "int":
    m_pSession = m_pNetwork.GetSessionFactory().CreateSession(m_sessionType)
    if None == m_pSession:
        return NTL_ERR_NET_CONNECTION_POOL_ALLOC_FAIL


    rc = m_pSession.Create(m_pNetwork)
    if NTL_SUCCESS != rc:
        RELEASE_SESSION(m_pSession)
        m_pSession = None
        return rc


    rc = m_pSession.PostConnect( self )
    if NTL_SUCCESS != rc:
        RELEASE_SESSION(m_pSession)
        m_pSession = None
        return rc


    rc = m_pSession.CompleteConnect( 0 )
    if NTL_SUCCESS != rc:
        NTL_PRINT( PRINT_SYSTEM, "Session[%X] CompleteConnect Error : Err:%d(%s)", m_pSession, rc, NtlGetErrorMessage(rc) )
        m_pSession.Close(False)
        return rc

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnAssociated(self, pNetwork) -> "int":
    if None == pNetwork:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == pNetwork)")
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG


    if None != m_pNetwork:
        NTL_PRINT(PRINT_SYSTEM, "(NULL != m_pNetwork) m_pNetwork = %016x", m_pNetwork)
        return NTL_ERR_SYS_OBJECT_ALREADY_CREATED


    m_pNetwork = pNetwork


    # --- OLD
    rc = CreateThread()
    if NTL_SUCCESS != rc:
        NTL_PRINT(PRINT_SYSTEM, "CreateThread() failed.(NTL_SUCCESS != rc) rc = %d", rc)
        return NTL_ERR_NET_THREAD_CREATE_FAIL

    # --- New -- HAS ISSUE: CREATES VERY HIGH PROCESS USAGE
    # if (m_dwRetryTime)
    # {
    # int rc = CreateThreadEx();
    # if (NTL_SUCCESS != rc)
    # {
    # NTL_PRINT(PRINT_SYSTEM, "CreateThreadEx() failed.(NTL_SUCCESS != rc) rc = %d", rc);
    # return NTL_ERR_NET_THREAD_CREATE_FAIL;
    # }
    # }
    # else
    # {
    # return DoConnect();
    # }

    return NTL_SUCCESS
