# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlIOCP.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlIOCP.cpp` (437 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #***********************************************************************************
#
#	File		:	NtlIOCP.cpp
#
#	Begin		:	2005-12-13
#
#	Copyright	:	¨Ï NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Windows I/O Completeion Port Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlIOCP import *  # noqa: F403 (it is fine)

from NtlNetwork import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)

from NtlError import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)
from NtlThread import *  # noqa: F403 (it is fine)


#---------------------------------------------------------------------------------------
#
#---------------------------------------------------------------------------------------
THREAD_CLOSE = (-1)  # thread terminate value
#---------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------
# Worker Thread class ( IOCP inner class )
#---------------------------------------------------------------------------------------
class CIocpWorkerThread(CNtlRunObject):
    # public:  (we are all consenting adults here)

    def __init__(self, pIOCP):
        SetArg( pIOCP )


    def Run(self) -> None:
        pIOCP = GetArg()

        rc = 0
        # #if defined(_WIN32)  (preprocessor? i barely know her)
        bResult = False
        dwBytesTransferred = 0


        while IsRunnable():
            pSession = None
            pIOContext = None

            bResult = GetQueuedCompletionStatus( pIOCP.m_hIOCP, dwBytesTransferred, (ULONG_PTR*) pSession, (LPOVERLAPPED*) pIOContext, INFINITE )


            if THREAD_CLOSE == pSession:
                NTL_PRINT(PRINT_SYSTEM, "Thread Close")
                return

            if None == pIOContext:
                NTL_PRINT(PRINT_SYSTEM, "NULL == pIOContext")
                continue

            pSession = pIOContext.param
            if None == pSession:
                NTL_PRINT(PRINT_SYSTEM, "pIOContext->param is NULL.(NULL == pSession)")
                continue


            if False == bResult:
                rc = GetLastError()
                #NTL_PRINT(PRINT_SYSTEM, "Session[%X] GQCS Error : Err:%d(%s)", pSession, rc, NtlGetErrorMessage(rc));
                pSession.Close(False)
            else:
                rc = pSession.CompleteIO(pIOContext, dwBytesTransferred)
                if NTL_SUCCESS != rc:
                    #	NTL_PRINT( PRINT_SYSTEM, "Session[%X] CompleteIO Error : Err:%d(%s)", pSession, rc, NtlGetErrorMessage(rc) );
                    pSession.Close(False)


            # Close상태로 변경되고 바로 Session이 Shutdown으로 변경 될 수 있으므로 위치를 이전
            pSession.DecreasePostIoCount()

        # end while(1)
        # #else
        # Linux: same loop on the epoll engine's completion port (NtlPlatformLinuxNet.h).
        # c.error != 0 is GetQueuedCompletionStatus returning FALSE for that operation.
        pPort = pIOCP.m_hIOCP

        while IsRunnable():
            c: "NtlNetCompletion" = None
            if False == NtlNetPortGet( pPort, c, INFINITE ):
                continue

            if THREAD_CLOSE == c.key:
                NTL_PRINT(PRINT_SYSTEM, "Thread Close")
                return

            if NTL_NET_USER_EVENT == c.error:
                # PostIOCPEvent( NETEVENT_REMOVE_ACCEPTING, pSession ): on Windows the worker reads the session
                # object as if it were an sIOCONTEXT (undefined behavior). Nothing in this worker handles it: ignored.
                NTL_PRINT(PRINT_SYSTEM, "IOCP user event %u ignored (Linux)", c.key)
                continue

            pIOContext = sIOCONTEXT( c.ctx )
            if None == pIOContext:
                NTL_PRINT(PRINT_SYSTEM, "NULL == pIOContext")
                continue

            pSession = pIOContext.param
            if None == pSession:
                NTL_PRINT(PRINT_SYSTEM, "pIOContext->param is NULL.(NULL == pSession)")
                continue

            if 0 != c.error:
                pSession.Close(False)
            else:
                rc = pSession.CompleteIO(pIOContext, c.bytes)
                if NTL_SUCCESS != rc:
                    pSession.Close(False)

            pSession.DecreasePostIoCount()
        # #endif


    def Close(self) -> None:
        pIocp = GetArg()
        if pIocp:
            # #if defined(_WIN32)
            PostQueuedCompletionStatus( pIocp.m_hIOCP, 0, THREAD_CLOSE, None )
            # #else
            NtlNetPortPost( pIocp.m_hIOCP, THREAD_CLOSE, None, 0, 0 )
            # #endif

        CNtlRunObject.Close()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_hIOCP( INVALID_HANDLE_VALUE ),
m_nCreatedThreads( 0 ),
m_pNetworkRef( None )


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
def Create(self, pNetwork, nCreateThreads, nConcurrentThreads) -> "int":
    if None == pNetwork or None != m_pNetworkRef:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == pNetwork || NULL != m_pNetworkRef) m_pNetworkRef = %016x", m_pNetworkRef)
        return NTL_FAIL


    m_pNetworkRef = pNetwork

    if 0 == nCreateThreads:
        si: "SYSTEM_INFO" = None
        GetSystemInfo(si)

        # The default number of threads ( 2 * number of processors + 2  )
        nCreateThreads = 2 * si.dwNumberOfProcessors + 2


    rc = CreateIOCP( nConcurrentThreads )
    if NTL_SUCCESS != rc:
        NTL_PRINT(PRINT_SYSTEM, "CreateIOCP( nConcurrentThreads ) failed.(NTL_SUCCESS != rc) nConcurrentThreads = %d, rc = %d", nConcurrentThreads, rc)
        return rc


    rc = CreateThreads( nCreateThreads )
    if NTL_SUCCESS != rc:
        NTL_PRINT(PRINT_SYSTEM, "CreateThreads( nCreateThreads ) failed.(NTL_SUCCESS != rc) nCreateThreads = %d, rc = %d", nCreateThreads, rc)
        return rc


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    if m_hIOCP != INVALID_HANDLE_VALUE:
        CloseThreads()
        # #if defined(_WIN32)
        .CloseHandle(m_hIOCP)
        # #else
        NtlNetPortDestroy( m_hIOCP )
        # #endif
        m_hIOCP = INVALID_HANDLE_VALUE


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateIOCP(self, nConcurrentThreads) -> "int":
    if INVALID_HANDLE_VALUE != m_hIOCP:
        NTL_PRINT(PRINT_SYSTEM, "(INVALID_HANDLE_VALUE != m_hIOCP) m_hIOCP = %016x", m_hIOCP)
        return NTL_FAIL

    # #if defined(_WIN32)
    m_hIOCP = CreateIoCompletionPort( INVALID_HANDLE_VALUE, None, None, nConcurrentThreads )
    if None == m_hIOCP:
        return GetLastError()
    # #else
    UNREFERENCED_PARAMETER( nConcurrentThreads )  # every worker thread takes completions
    pPort = NtlNetPortCreate()
    if None == pPort:
        return errno ? errno : NTL_FAIL
    m_hIOCP = pPort
    # #endif


    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateThreads(self, nOpenThreads) -> "int":
    if 0 == nOpenThreads:
        NTL_PRINT(PRINT_SYSTEM, "(0 == nOpenThreads)")
        return NTL_ERR_SYS_INPUT_PARAMETER_WRONG


    for i in range(0, nOpenThreads):
        strName: "CNtlString" = None
        strName.Format("IOCP Worker[%03d]", i)

        pIOCPWorker = CIocpWorkerThread( self )
        if None == pIOCPWorker:
            NTL_PRINT(PRINT_SYSTEM, "\"new CIocpWorkerThread( this )\" failed.")
            return NTL_ERR_SYS_MEMORY_ALLOC_FAIL

        pThread = tThreadFactory.Instance().CreateThread( pIOCPWorker, strName.c_str(), True )
        if None == pThread:
            NTL_PRINT(PRINT_SYSTEM, "CNtlThreadFactory::CreateThread( pIOCPWorker, strName, true ) failed.(NULL == pThread)")
            CloseThreads()
            SAFE_DELETE( pIOCPWorker )
            return NTL_ERR_THREAD_CREATE_FAIL

        m_lstWorkers.push_back(pThread)
        pThread.Start()

        m_nCreatedThreads += 1

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CloseThreads(self) -> None:
    for i in range(0, m_nCreatedThreads):
        # #if defined(_WIN32)
        PostQueuedCompletionStatus( m_hIOCP, 0, THREAD_CLOSE, None )
        # #else
        NtlNetPortPost( m_hIOCP, THREAD_CLOSE, None, 0, 0 )
        # #endif

    for d in :list<CNtlThread*>.iterator it = m_lstWorkers.begin(); it != m_lstWorkers.end(); it += 1:
        pGarbageThread = *it
        if pGarbageThread:
            pGarbageThread.Join()
            tThreadFactory.Instance().SingleGarbageCollect(pGarbageThread)

    m_lstWorkers.clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Associate(self, hSock, pCompletionKey) -> "int":
    if None == m_hIOCP:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == m_hIOCP)")
        return NTL_ERR_NET_INVALID_COMPLETE_IO_HANDLE


    # #if defined(_WIN32)
    handle = CreateIoCompletionPort( hSock, m_hIOCP, pCompletionKey, 0 )
    if None == handle:
        NTL_PRINT(PRINT_SYSTEM, "I/O completion port couldn't be created.(NULL == handle) hSock = %016x, m_hIOCP = %016x, pCompletionKey = %016x", hSock, m_hIOCP, pCompletionKey)
        return GetLastError()
    # #else
    if INVALID_HANDLE_VALUE == m_hIOCP:
        NTL_PRINT(PRINT_SYSTEM, "(INVALID_HANDLE_VALUE == m_hIOCP)")
        return NTL_ERR_NET_INVALID_COMPLETE_IO_HANDLE

    rc = NtlNetAssociate( hSock, m_hIOCP, pCompletionKey )
    if 0 != rc:
        NTL_PRINT(PRINT_SYSTEM, "NtlNetAssociate failed: hSock = %d, pCompletionKey = %p, errno = %d", hSock, pCompletionKey, rc)
        return rc
    # #endif

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def PostIOCPEvent(self, wParam, lParam) -> "int":
    if m_hIOCP == None:
        NTL_PRINT(PRINT_SYSTEM, "(NULL == m_hIOCP)")
        return NTL_ERR_NET_INVALID_COMPLETE_IO_HANDLE

    # #if defined(_WIN32)
    if PostQueuedCompletionStatus(m_hIOCP, 0, wParam, lParam) == False:
        return GetLastError()
    # #else
    if False == NtlNetPortPost(m_hIOCP, wParam, lParam, 0, NTL_NET_USER_EVENT):
        return NTL_ERR_NET_INVALID_COMPLETE_IO_HANDLE
    # #endif

    return NTL_SUCCESS
