# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMStateBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMStateBase.h` (250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMStateBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: Finite state machine base class
#
# Desc         :
#


# #ifndef __NTL_FSM_STATEBASE_H__  (preprocessor? i barely know her)
__NTL_FSM_STATEBASE_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMAgent = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorBase = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

# 아래의 new class_name 과 delete pState를 NTL_NEW 와 NTL_DELETE로 바꾸지 말아 주세요
# by Jang HyungSuk.

DECLEAR_FSMSTATE_FACTROY = lambda class_name: None
\
CNtlFSMStateBase* CreateStateFactory(void) \
{ \
return class_name
\
\
void DestroyStateFactory(CNtlFSMStateBase *pState) \
{ \
del pState
\

#/////////////////////////////////////////////

CREATE_FSMSTATE_FACTORY = lambda state_inst: None
state_inst.CreateStateFactory()

DELETE_FSMSTATE_FACTORY = lambda state_inst: None
state_inst.DestroyStateFactory(state_inst)

#/////////////////////////////////////////////

MAX_FSMS_NAME = 32

#/< FSM State 클래스들의 부모 추상 클래스
class CNtlFSMStateBase:
    # protected:  (we are all consenting adults here)
    self.m_bTerminate: "RwBool" = None

    self.m_strName = [None] * MAX_FSMS_NAME  # was RwChar[MAX_FSMS_NAME]
    self.m_uiStateId: "RwUInt32" = None
    self.m_uiNextStateId: "RwUInt32" = None
    self.m_uiFlags: "RwUInt32" = None
    self.m_bFinish: "RwBool" = None
    list m_listBehavior
    list m_listPLEntity

    self.m_pActor: "CNtlSobActor" = None
    self.m_pStacked: "CNtlFSMStateBase" = None

    def __init__(self): ...

    # protected:  (we are all consenting adults here)
    def RemoveAllPLEntity(self) -> None: ...

    # public:  (we are all consenting adults here)

    self.operator = (const CNtlFSMStateBase& State)
    def __del__(self): ...

    #
    # state의 생성/소멸의 factory 함수.
    @abstractmethod
    def CreateStateFactory(self) -> "CNtlFSMStateBase": ...
    @abstractmethod
    def DestroyStateFactory(self, pState) -> None: ...

    #
    # state의 생성/소멸시 호출되는 함수.
    def Create(self) -> "RwBool":
        return True
    def Destroy(self) -> None: ...

    #
    # state의 update/event 처리 함수.
    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...

    def Dump(self, dump) -> None: ...  #/< Data Dump
    def Clone(self, pState) -> None: ...  #/< State Clone

    #--- Property Methods-----------------------------//
    def SetStateName(self, pName) -> None: ...
    def GetStateName(self) -> "RwChar": ...

    def SetStateId(self, uiStateId) -> None: ...
    def GetStateId(self) -> "RwUInt32": ...

    def SetNextStateId(self, uiNextStateId) -> None: ...
    def GetNextStateId(self) -> "RwUInt32": ...

    def SetFlags(self, uiFlags) -> None: ...
    def GetFlags(self) -> "RwUInt32": ...

    def SetActor(self, pActor) -> None: ...
    def GetActor(self) -> "CNtlSobActor": ...

    #
    # 현재의 state가 끝나고, 예전 state로 복귀할 때 사용하는 함수.(move => jump가 들어오면 move 상태를 queuing 시킨다.)
    def SetQueued(self, pQueuedState) -> None: ...
    def GetQueued(self) -> "CNtlFSMStateBase": ...
    def ReleaseQueued(self) -> None: ...

    #
    # 현재의 state가 끝났는지를 검사하는 함수.
    def ResetFinish(self) -> None: ...
    def Finish(self) -> None: ...
    def IsFinish(self) -> "RwBool": ...

    #
    # 현재의 state에서 avtive된 behavior를 설정하는 함수.
    def AddBehavior(self, pBehavior) -> None: ...
    def GetBehaviorCount(self) -> "RwInt32": ...
    def GetBehavior(self, iIdx) -> "CNtlBehaviorBase": ...
    def RemoveAllBehavior(self) -> None: ...
    def UpdateBehavior(self) -> None: ...

    def AddPLEntity(self, pPLEntity) -> None: ...  #/< Visual 추가한다.
    def GetFSMAgent(self) -> "CNtlFSMAgent": ...  #/< 현재 Agent를 얻어온다.
    def IsActorActiveState(self) -> "RwBool": ...  #/< 객체가 Active 가능한 상태인가?

    def Terminate(self, bTerminate) -> None: ...

def SetStateName(self, pName) -> None:
    strcpy_s(m_strName, pName)

def GetStateName(self) -> "RwChar":
    return m_strName


def SetStateId(self, uiStateId) -> None:
    m_uiStateId = uiStateId

def GetStateId(self) -> "RwUInt32":
    return m_uiStateId

def SetNextStateId(self, uiNextStateId) -> None:
    m_uiNextStateId = uiNextStateId

def GetNextStateId(self) -> "RwUInt32":
    return m_uiNextStateId

def SetFlags(self, uiFlags) -> None:
    m_uiFlags = uiFlags

def GetFlags(self) -> "RwUInt32":
    return m_uiFlags

def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

def SetQueued(self, pStackedState) -> None:
    m_pStacked = CNtlFSMStateBase(pStackedState)

def GetQueued(self) -> "CNtlFSMStateBase":
    return m_pStacked

def GetBehaviorCount(self) -> "RwInt32":
    return m_listBehavior.size()

def GetBehavior(self, iIdx) -> "CNtlBehaviorBase":
    if iIdx >= m_listBehavior.size():
        return None

    iNum = 0
    list.iterator it
    for it in range(m_listBehavior.begin(), m_listBehavior.end()):
        if iIdx == iNum:
            return (*it)
        iNum += 1

    return None

def ResetFinish(self) -> None:
    m_bFinish = False

def Finish(self) -> None:
    m_bFinish = True

def IsFinish(self) -> "RwBool":
    return m_bFinish


# #endif
