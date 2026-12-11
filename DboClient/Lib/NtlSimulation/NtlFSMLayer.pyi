# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMLayer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMLayer.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: Finite state machine class
#
# Desc         :
#

# #ifndef __NTL_FSMLAYER_H__  (preprocessor? i barely know her)
__NTL_FSMLAYER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)

CNtlFSMBase = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMAgent = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorBase = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMLayer:
    # protected:  (we are all consenting adults here)

    self.m_pActor: "CNtlSobActor" = None
    self.m_pAgent: "CNtlFSMAgent" = None  # fsm agent instance pointer
    self.m_pFSM: "CNtlFSMBase" = None  # fsm instance pointer
    self.m_pState: "CNtlFSMStateBase" = None  # fsm state instance pointer

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiController) -> "RwBool":
        return True
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def Dump(self, dump) -> None: ...

    def NotifyUpdateChangeState(self, uiOldStateId, uiNextStateId) -> None: ...  #/< update notify function(state change)
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...  #/< event notify function(state change)

    def GetBattleAdjustMove(self) -> "CNtlBehaviorBase":  # tw: char act layer only
        return None

    def GetFSMAgent(self) -> "CNtlFSMAgent": ...  #/< agent instance를 얻어오는 함수.
    def GetFSM(self) -> "CNtlFSMBase": ...  #/< instance를 얻어오는 함수.
    def GetCurrentState(self) -> "CNtlFSMStateBase": ...  #/< current state를 얻어오는 함수.

    def SetActor(self, pActor) -> None: ...  #/< actor 설정 함수.
    def GetActor(self) -> "CNtlSobActor": ...


def GetFSMAgent(self) -> "CNtlFSMAgent":
    return m_pAgent

def GetFSM(self) -> "CNtlFSMBase":
    return m_pFSM

def GetCurrentState(self) -> "CNtlFSMStateBase":
    return m_pState

def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

# #endif
