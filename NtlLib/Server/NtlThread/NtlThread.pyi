# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlThread/NtlThread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlThread/NtlThread.h` (349 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlThread.h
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

# #ifndef __NTLTHREAD_H__  (preprocessor? i barely know her)
__NTLTHREAD_H__ = True

LOKI_CLASS_LEVEL_THREADING = True
from Singleton import *  # noqa: F403 (it is fine)

from NtlLinkList import *  # noqa: F403 (it is fine)
from NtlString import *  # noqa: F403 (it is fine)
from NtlEvent import *  # noqa: F403 (it is fine)
from NtlMutex import *  # noqa: F403 (it is fine)


CThreadKey = object  # forward declaration (python: "what is a forward declaration")
CNtlThread = object  # forward declaration (python: "what is a forward declaration")  # declared before CNtlRunObject names it as a friend (gcc/clang need it, MSVC accepts both)
CThreadHelper = object  # forward declaration (python: "what is a forward declaration")

#---------------------------------------------------------------------------------------
# CNtlRunObject : 쓰레드 로직 객체 클래스
#---------------------------------------------------------------------------------------
class CNtlRunObject:
    # friend class CNtlThread  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_arg(0), m_pOwner(0), m_bRunning(true)

        def __del__(self):
            pass


        # public:  (we are all consenting adults here)

    # 쓰레드 프로그램은 이 함수를 Override하여 Application Logic을 작성
    def Run(self) -> None:
        pass

    #
    def Close(self) -> None:
        m_bRunning = False


    # public:  (we are all consenting adults here)

    # 쓰레드 작업 종료 및 쓰레드 관련 리소스 해제
    def Terminate(self) -> None: ...

    #
    def GetArg(self) -> None:
        return m_arg

    #
    def SetArg(self, arg) -> None:
        m_arg = arg

    # 소유 쓰레드 반환
    def GetThread(self) -> "CNtlThread":
        return m_pOwner

    # unconditional wait
    def Wait(self) -> None: ...

    # conditional wait
    def Wait(self, millisecs) -> "int": ...

    # 소유 쓰레드를 종료
    def Exit(self) -> None: ...

    # 소유 쓰레드의 이름을 반환한다
    def GetName(self) -> "char": ...

    #
    def IsRunnable(self) -> "bool":
        return m_bRunning

    #
    def SetRunnable(self, bRunning) -> None:
        m_bRunning = bRunning


    # private:  (we are all consenting adults here)

    # 소유 쓰레드
    def SetThread(self, pOwner) -> None:
        m_pOwner = pOwner


    # protected:  (we are all consenting adults here)

    self.m_arg: "void" = None

    # private:  (we are all consenting adults here)

    self.m_pOwner: "CNtlThread" = None

    self.m_bRunning: "bool" = None



#---------------------------------------------------------------------------------------
# CNtlThread : 쓰레드 객체 클래스
#---------------------------------------------------------------------------------------
class CNtlThread(CNtlLinkObject):
    # friend class CThreadkey  (python has no friends)
    # friend class CThreadHelper  (python has no friends)
    # friend class CNtlThreadFactory  (python has no friends)

    # public:  (we are all consenting adults here)

    # 쓰레드 상태
    class STATUS(IntEnum):
        eSTATUS_NOT_RUNNING = 0  # 동작하지 않는 상태 ( 초기 상태 )
        eSTATUS_PREPARING_TO_RUN = auto()  # 동작 준비 상태
        eSTATUS_RUNNING = auto()  # 동작 상태
        eSTATUS_PAUSED = auto()  # 멈춤 상태
        eSTATUS_DEAD = auto()  # 종료 상태

        MAX_STATUS = auto()


    # public:  (we are all consenting adults here)

    # AutoDelete의 경우 RunObject는 반드시 Heap에 생성하고 종료시 삭제할 것.
    def __init__(self, pRunObject, name="Unknown Thread", bAutoDelete=False): ...

    def __del__(self): ...


    # private:  (we are all consenting adults here)

    def __init__(self, CNtlThread): ...

    self.operator = (const CNtlThread &)


    # public:  (we are all consenting adults here)

    # Thread를 종료하기위해 외부에서 호출되야 하는 함수
    def Close(self) -> None: ...

    # public:  (we are all consenting adults here)

    # Thread 종료
    def CleanUp(self) -> None: ...

    # 실제 Thread Loop에서 호출되는 함수, 내부적으로 Runnable의 run을 호출한다
    def Execute(self) -> None: ...


    # public:  (we are all consenting adults here)

    # 초기화
    def Init(self) -> None: ...

    # Get Next Thread ( in Current Linked List )
    def GetNextThread(self) -> "CNtlThread":
        return self.GetNext()

    # conditional wait
    def Wait(self) -> None: ...

    # unconditional wait
    def Wait(self, millisecs) -> "int": ...

    # Thread를 종료시킨다
    def Exit(self) -> None: ...

    # 호출자는 Thread가 종료될때까지 블락된다
    def Join(self) -> None: ...

    # 쓰레드 생성뒤에 반드시 호출하여야 동작한다. ( 실제 Thread 생성 )
    def Start(self) -> None: ...

    # Thread이름 반환
    def GetName(self) -> "char":
        return m_strName.c_str()

    # Thread에 연결된 Runnable 객체 반환
    def GetRunObject(self) -> "CNtlRunObject":
        return m_pRunObject

    # attribute 설정
    def SetArg(self, arg) -> None:
        m_pRunObject.SetArg(arg)

    # attribute 반환
    def GetArg(self) -> None:
        return m_pRunObject.GetArg()

    #
    def IsAutoDelete(self) -> "bool":
        return m_bAutoDelete

    # 상태체크
    def IsStatus(self, status) -> "bool":
        return status == m_status

    #
    def GetStatusString(self) -> "char": ...

    #
    def SetSignaled(self, bSignaled) -> None:
        m_bSignaled = bSignaled

    #
    def IsSignaled(self) -> "bool":
        return m_bSignaled




    # 해당되는 Thread에 시그널을 보낸다 ( static )
    def Notify(self, pThread) -> None: ...

    # 현재 Thread를 반환한다 ( static )
    def GetCurrentThread(self) -> "CNtlThread": ...

    # Main Thread를 반환한다
    def GetMainThread(self) -> "CNtlThread":
        return m_pMainThread

    #
    def UnitTest(self) -> None: ...


    # protected:  (we are all consenting adults here)


    self.m_strName: "CNtlString" = None

    self.m_status: "STATUS" = None


    self.m_hThread: "HANDLE" = None

    self.m_threadID: "unsigned" = None

    self.m_event: "CNtlEvent" = None

    self.m_bSignaled: "bool" = None

    self.m_bAutoDelete: "bool" = None

    self.m_pRunObject: "CNtlRunObject" = None


    # protected:  (we are all consenting adults here)

    self.m_pThreadKey: "CThreadKey" = None

    self.m_pMainThread: "CNtlThread" = None




#---------------------------------------------------------------------------------------
# NtlThreadFactory : 쓰레드 생성 및 소멸 처리를 담당하는 Factory 클래스
#---------------------------------------------------------------------------------------
class CNtlThreadFactory:
    # friend class CNtlThread  (python has no friends)
    # friend class CThreadHelper  (python has no friends)  # 클래스 내부용
    # friend class CNtlRunObject  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...


    # public:  (we are all consenting adults here)


    def GarbageCollect(self, bShutDown=False) -> None: ...

    def SingleGarbageCollect(self, pGarbageThread) -> None: ...

    #close


    # public:  (we are all consenting adults here)

    def Shutdown(self) -> None: ...

    def CloseAll(self) -> None: ...

    def JoinAll(self) -> None: ...

    def CreateThread(self, pRunObject, name="Unnamed Thread", bAutoDelete=False) -> "CNtlThread": ...

    def AllThreadDump(self) -> None: ...  #new


    # protected:  (we are all consenting adults here)

    self.m_ThreadList: "CNtlLinkList" = None

    self.m_Mutex: "CNtlMutex" = None

    self.m_bClosed: "bool" = None


tThreadFactory = Loki.SingletonHolder<CNtlThreadFactory, Loki.CreateUsingNew, Loki.DefaultLifetime, Loki.ClassLevelLockable>


def Wait(self) -> None:
    m_pOwner.Wait()

def Terminate(self) -> None:
    Close()

    if GetThread():
        if GetThread().IsStatus(CNtlThread.eSTATUS_RUNNING) or GetThread().IsStatus(CNtlThread.eSTATUS_PAUSED) or GetThread().IsStatus(CNtlThread.eSTATUS_DEAD):
            GetThread().Join()

        tThreadFactory.Instance().SingleGarbageCollect(GetThread())

def Wait(self, millisecs) -> "int":
    return m_pOwner.Wait( millisecs )

def Exit(self) -> None:
    m_pOwner.Exit()

def GetName(self) -> "char":
    return m_pOwner.GetName()


# #endif // __NTLTHREAD_H__
