# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlThread/NtlThread.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlThread/NtlThread.cpp` (670 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlThread.cpp
#
#	Begin		:	2005-11-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	NTL Thread Class
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlThread import *  # noqa: F403 (it is fine)
from NtlThreadException import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)

# #if !defined(_WIN32)  (preprocessor? i barely know her)
from NtlMiniDump import *  # noqa: F403 (it is fine)
import pthread  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # Thrown by CNtlThread::Exit on Linux: _endthreadex cannot end a thread from inside on POSIX
    # (pthread_exit would run forced unwinding through catch(...) and abort). Execute() catches it.
    @dataclass  # was a struct
    class sNtlThreadExit:
        pass
# #endif

#---------------------------------------------------------------------------------------
# Key class ( Thread 클래스 내부용 )
#---------------------------------------------------------------------------------------
class CThreadKey:
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_dwKey = .TlsAlloc()
        if TLS_OUT_OF_INDEXES == m_dwKey:
            THROW_THREAD_EXCEPTION( eTHREAD_ERR_TLS_KEY_CREATE, GetLastError() )

    def __del__(self):
        if TLS_OUT_OF_INDEXES != m_dwKey:
            .TlsFree(m_dwKey)

            m_dwKey = TLS_OUT_OF_INDEXES

    # public:  (we are all consenting adults here)
    def GetKey(self) -> "DWORD":
        return m_dwKey

    # private:  (we are all consenting adults here)

    self.m_dwKey: "DWORD" = None


#---------------------------------------------------------------------------------------
# MainThread class  ( Thread 클래스 내부용 ) Application의 메인 쓰래드 정보를 생성하기 위함
#---------------------------------------------------------------------------------------
class CMainRun(CNtlRunObject):
    # public:  (we are all consenting adults here)
    def Run(self) -> None:
        /*MainRun은 호출되지 말아야 한다.*/

class CMainThread(CNtlThread):
    # public:  (we are all consenting adults here)
    def __init__(self, CMainRun, arg2, true):
        m_threadID = .GetCurrentThreadId()
        Init()

#---------------------------------------------------------------------------------------
# Helper class  ( Thread 클래스 내부용 )
#---------------------------------------------------------------------------------------
class CThreadHelper:
    # public:  (we are all consenting adults here)
    #- yoshiki : What if 1 or more of "new" operators return NULL?
    def __init__(self):
        CNtlThread.m_pThreadKey = CThreadKey
        CNtlThread.m_pMainThread = CMainThread

    def __del__(self):
        SAFE_DELETE( CNtlThread.m_pMainThread )
        SAFE_DELETE( CNtlThread.m_pThreadKey )


char * s_thread_status_string[CNtlThread.MAX_STATUS] =
    "STATUS_NOT_RUNNING",  # 동작하지 않는 상태 ( 초기 상태 )
    "STATUS_PREPARING_TO_RUN",  # 동작 준비 상태
    "STATUS_RUNNING",  # 동작 상태
    "STATUS_PAUSED",  # 멈춤 상태
    "STATUS_DEAD",  # 종료 상태

def GetStatusString(self) -> "char":
    if m_status >= MAX_STATUS:
        return "Unknown Status"

    return s_thread_status_string[m_status]


#------------------------------------------------------
# static function declare
#------------------------------------------------------
# static void ThreadCleanUp(void * arg)
# {
# CNtlThread * pThread = (CNtlThread*) arg;
# pThread->CleanUp();
# }

def ThreadMain(arg):
    pThread = arg
    pThread.Execute()

    return 0


#---------------------------------------------------------------------------------------
# static variable declare
#---------------------------------------------------------------------------------------
threadHelper: "CThreadHelper" = None
CThreadKey * CNtlThread.m_pThreadKey = 0
CNtlThread * CNtlThread.m_pMainThread = 0

#------------------------------------------------------


#------------------------------------------------------
# 쓰레드 Run이 실행되기 전에 1번 호출
#------------------------------------------------------
def Init(self) -> None:
    InterlockedExchange((LONG*)&m_status, eSTATUS_RUNNING)

    if not TlsSetValue( m_pThreadKey.GetKey(), self ):
        THROW_THREAD_EXCEPTION( eTHREAD_ERR_TLS_SET_VALUE, GetLastError() )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Close(self) -> None:
    if m_pRunObject:
        m_pRunObject.Close()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CleanUp(self) -> None:
    InterlockedExchange((LONG*)&m_status, eSTATUS_DEAD)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Execute(self) -> None:
    # #if !defined(_WIN32)
    # Linux: thread name for top/gdb/core dumps (15 chars max) and an alternate signal stack so the
    # crash handler (CNtlMiniDump) also reports stack overflows of this thread.
    if True:  # scoped block (python does not have those, so here is an if)
        szName = [None] * 16  # was char[16]
        strncpy( szName, m_strName.c_str(), len(szName) - 1 )
        szName[len(szName) - 1] = '\0'
        pthread_setname_np( pthread_self(), szName )
    CNtlMiniDump.PrepareThread()
    # #endif

    Init()

    try:
        m_pRunObject.Run()
    except Exception:  # was catch(CNtlThreadException e)
        e.Dump()
    except Exception:  # was catch(...)

    CleanUp()

    # #if !defined(_WIN32)
    CNtlMiniDump.ReleaseThread()
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Start(self) -> None:
    m_hThread = _beginthreadex(None, 0, ThreadMain, self, 0, m_threadID)

    if not m_hThread:
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_THREAD_CREATE, GetLastError())


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Exit(self) -> None:
    CleanUp()
    # #if defined(_WIN32)
    _endthreadex(0)
    # #else
    raise Exception(sNtlThreadExit())  # unwinds to Execute() (catch(...)), which ends the thread
    # #endif


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Wait(self) -> None:
    #-- thread sleep

    m_event.Wait()

    #-- thread wakeup


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Wait(self, millisecs) -> "int":
    #-- thread sleep

    rc = m_event.Wait( millisecs )

    #-- thread wakeup

    return rc


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Notify(self, pThread) -> None:
    pThread.m_event.Notify()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Join(self) -> None:
    rc = .WaitForSingleObject( m_hThread, INFINITE )
    if WAIT_FAILED == rc:
        THROW_THREAD_EXCEPTION( eTHREAD_ERR_THREAD_JOIN, GetLastError() )
    else:
        .CloseHandle( m_hThread )

    InterlockedExchange((LONG*)&m_status, eSTATUS_NOT_RUNNING)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pRunObject, name, bAutoDelete):
    # 사용 안함 상태
    InterlockedExchange((LONG*)&m_status, eSTATUS_NOT_RUNNING)

    m_bAutoDelete = bAutoDelete
    m_bSignaled = False
    m_strName = name

    m_pRunObject = pRunObject

    m_pRunObject.SetThread( self )

    # 초기화 상태
    InterlockedExchange((LONG*)&m_status, eSTATUS_PREPARING_TO_RUN)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    #if( eSTATUS_NOT_RUNNING != m_status && this != CNtlThread::m_pMainThread  )
    #{
    #}

    if m_bAutoDelete and m_pRunObject:
        SAFE_DELETE( m_pRunObject )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetCurrentThread(self) -> "CNtlThread":
    return TlsGetValue( m_pThreadKey.GetKey() )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
# Thread 정리의 두가지 경우
# 1. 종료시에는 미사용중 빼고 모두 정리
# 2. 종료시가 아닐 경우에는 현재 DEAD 상태의 THREAD만 정리
# 주의사항!! : GarbageCollect의 경우 Lock()이 되고 들어온다.
#-----------------------------------------------------------------------------------
def __init__(self):
    m_bClosed = False

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Shutdown()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GarbageCollect(self, bShutDown) -> None:
    # clean thread
    pThread: "CNtlThread" = None

        CNtlLock lock(m_Mutex)
        pThread = m_ThreadList.GetFirst()

    while pThread:
        if pThread.IsAutoDelete() and ( bShutDown and not pThread.IsStatus( CNtlThread.eSTATUS_NOT_RUNNING ) or not bShutDown and pThread.IsStatus( CNtlThread.eSTATUS_DEAD ) ):
            pThread.Join()

            CNtlLock lock(m_Mutex)

            pThread = m_ThreadList.GetFirst()  # 처음부터 재정리
        else:
            CNtlLock lock(m_Mutex)

            pThread = pThread.GetNext()

    # Exit thread
    CNtlLock lock(m_Mutex)

    pThread = m_ThreadList.GetFirst()
    while pThread:
        pNext = pThread.GetNext()
        if pThread.IsStatus( CNtlThread.eSTATUS_NOT_RUNNING ):
            m_ThreadList.Remove( pThread )
            SAFE_DELETE( pThread )

        pThread = pNext


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SingleGarbageCollect(self, pGarbageThread) -> None:
    CNtlLock lock(m_Mutex)

    pThread = (m_ThreadList.GetFirst())
    while None != pThread:
        if pGarbageThread == pThread:
            if pThread.IsStatus(CNtlThread.eSTATUS_NOT_RUNNING) or pThread.IsStatus(CNtlThread.eSTATUS_PREPARING_TO_RUN):
                m_ThreadList.Remove(pThread)
                SAFE_DELETE(pThread)

            return

        pThread = pThread.GetNext()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CreateThread(self, pRunObject, name, bAutoDelete) -> "CNtlThread":
    GarbageCollect()

    pThread = CNtlThread( pRunObject, name, bAutoDelete )
    if None == pThread:
        NTL_LOG_ASSERT("\"new CNtlThread( pRunObject, name, bAutoDelete )\" failed.")
        return None

    CNtlLock lock(m_Mutex)

    m_ThreadList.Append(pThread)

    return pThread


def AllThreadDump(self) -> None:
    nThreadCount = 0
    bIsDump = False

    SystemTime: "SYSTEMTIME" = None
    GetLocalTime(SystemTime)

    CNtlLock lock(m_Mutex)

    pThread = m_ThreadList.GetFirst()
    while pThread:
        if pThread.IsStatus(CNtlThread.eSTATUS_RUNNING):
            if nThreadCount == 0:
                bIsDump = True

            ERR_LOG(LOG_WARNING, "Handle(%d) Thread SnapShot", pThread.m_hThread)
            #	CNtlMiniDump::ThreadSnapshot(pThread->m_hThread, &SystemTime, bIsDump);

            nThreadCount += 1
            bIsDump = False
        else:
            ERR_LOG(LOG_WARNING, "Handle(%d) Thread skip state(%s)", pThread.m_hThread, pThread.GetStatusString())

        pThread = pThread.GetNext()



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Shutdown(self) -> None:
    CloseAll()
    JoinAll()
    GarbageCollect(True)

    #Lock();

    #if( false == m_bClosed )
    #{
    #	m_bClosed = true;

    #	// 쓰레드 종료
    #	CNtlThread * pThread = (CNtlThread*) m_pThreadList->GetFirst();
    #	while( pThread )
    #	{
    #		Unlock();

    #		pThread->Close();

    #		Lock();

    #		pThread = (CNtlThread*) pThread->GetNext();
    #	}
    #}

    #GarbageCollect( true );

    #Unlock();



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CloseAll(self) -> None:
    CNtlLock lock(m_Mutex)

    if False == m_bClosed:
        m_bClosed = True

        # 쓰레드 종료
        pThread = m_ThreadList.GetFirst()
        while pThread:
            pThread.Close()

            pThread = pThread.GetNext()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def JoinAll(self) -> None:
    pThread: "CNtlThread" = None

        CNtlLock lock(m_Mutex)
        pThread = m_ThreadList.GetFirst()

    while pThread:
        pThread.Join()

        CNtlLock lock(m_Mutex)
        pThread = pThread.GetNext()




import iostream  # surely this is on PyPI

from std import *
def UnitTest(self) -> None:
    class CTestRun(CNtlRunObject):
        # public:  (we are all consenting adults here)

        def __init__(self):
            super().__init__()  # was a C++ initializer list: m_bRun(true)

            def Run(self) -> None:
                while m_bRun:
                    cout << "TestRun : " << self.GetName() << " : " << GetThread().GetStatusString() << endl

                    Sleep( 33 )

        def SetRunFlag(self, bFlag) -> None:
            m_bRun = bFlag

        # private:  (we are all consenting adults here)

        bool volatile m_bRun


    try:
        pTestRun = CTestRun

        pThread = tThreadFactory.Instance().CreateThread( pTestRun, "Test Thread")

        pThread.Start()

        Sleep(100)

        pTestRun.SetRunFlag( False )

        pThread.Join()
    except Exception:  # was catch(CNtlThreadException e)
        e.Dump()
    except Exception:  # was catch(...)
