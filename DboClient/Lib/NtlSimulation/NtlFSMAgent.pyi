# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMAgent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMAgent.h` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMAgent.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: FSM agent base class
#
# Desc         :
#


# #ifndef __NTL_FSM_AGENT_H__  (preprocessor? i barely know her)
__NTL_FSM_AGENT_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)

CNtlFSMController = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMEventQueue = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMAgent:
    # protected:  (we are all consenting adults here)

    self.m_pActor: "CNtlSobActor" = None
    self.m_pController: "CNtlFSMController" = None
    self.m_pEventQueued: "CNtlFSMEventQueue" = None
    self.m_uiCurrStateId: "RwUInt32" = None
    self.m_uiNextStateId: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool":
        return True
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def Dump(self, dump) -> None: ...  #/< Data Dump

    def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None: ...  #/< update notify function(state change).
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...  #/< event notify function.

    @abstractmethod
    def AcquireNextState(self, uiCurrStateId) -> "RwUInt32": ...  #/< Next State를 결정한다.
    def SetController(self, pController) -> None: ...  #/< Agent에 Controller를 추가한다.

    def AddEvent(self, pMsg) -> None: ...  #/< Agent에 Event를 Queuing 한다.
    def RemoveAllEvents(self) -> None: ...  #/< Agent에 Queuing된 모든 Event를 삭제한다.
    def EventProc(self) -> None: ...  #/< Agent에 Queuing된 Event를 처리한다.
    def IsQueuingEventExist(self) -> "RwBool": ...

    #-- 게임적인 속성값들을 얻어오는 함수들
    def IsFightingMode(self) -> "RwBool": ...
    def IsAirMode(self) -> "RwBool": ...
    def IsClickDisable(self) -> "RwBool": ...
    def IsClientUIDisable(self) -> "RwBool": ...
    def IsAttackDisallow(self) -> "RwBool": ...
    def IsDie(self) -> "RwBool": ...

    #--- Property -----
    def SetActor(self, pActor) -> None: ...
    def GetActor(self) -> "CNtlSobActor": ...

    def SetCurrStateId(self, uiCurrStateId) -> None: ...
    def GetCurrStateId(self) -> "RwUInt32": ...

    def SetNextStateId(self, uiNextStateId) -> None: ...
    def GetNextStateId(self) -> "RwUInt32": ...
    def SetNextStateClear(self) -> None: ...



def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

def SetCurrStateId(self, uiCurrStateId) -> None:
    m_uiCurrStateId = uiCurrStateId

def GetCurrStateId(self) -> "RwUInt32":
    return m_uiCurrStateId

def SetNextStateId(self, uiNextStateId) -> None:
    m_uiNextStateId = uiNextStateId

def GetNextStateId(self) -> "RwUInt32":
    return m_uiNextStateId

def SetNextStateClear(self) -> None:
    m_uiNextStateId = NTL_FSMSID_INVALID

def IsFightingMode(self) -> "RwBool":
    return False

def IsAirMode(self) -> "RwBool":
    return False

def IsClickDisable(self) -> "RwBool":
    return False

def IsClientUIDisable(self) -> "RwBool":
    return False

def IsAttackDisallow(self) -> "RwBool":
    return False

def IsDie(self) -> "RwBool":
    return False

# #endif
