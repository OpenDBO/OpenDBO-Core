# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMController.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMController.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: FSM controller base class
#
# Desc         :
#


# #ifndef __NTL_FSM_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_FSM_CONTROLLER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMAgent = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMController:
    # protected:  (we are all consenting adults here)

    self.m_uiControllerId: "RwUInt32" = None
    self.m_pActor: "CNtlSobActor" = None
    self.m_pAgent: "CNtlFSMAgent" = None

    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiControllerId = 0
        m_pActor = None
        m_pAgent = None
    def __del__(self):
        pass

    @abstractmethod
    def Update(self, fElapsed) -> None: ...
    @abstractmethod
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    @abstractmethod
    def NotifyUpdateChangeState(self, uiOldState, uiNextState) -> None: ...  #/< update notify function(state change)
    @abstractmethod
    def NotifyEvents(self, pMsg, uiEventResult, uiParam1, uiParam2) -> None: ...  #/< event notify function(state change)

    def Dump(self, dump) -> None:
        dump << "controller id : " << m_uiControllerId << "\n"
        dump.Dump()

    #--- Property 함수들 ---//

    def SetControllerId(self, uiStateId) -> None: ...
    def GetControllerId(self) -> "RwUInt32": ...

    def SetAgent(self, pAgent) -> None: ...
    def GetAgent(self) -> "CNtlFSMAgent": ...

    def SetActor(self, pActor) -> None: ...
    def GetActor(self) -> "CNtlSobActor": ...

def SetControllerId(self, uiStateId) -> None:
    m_uiControllerId = uiStateId

def GetControllerId(self) -> "RwUInt32":
    return m_uiControllerId


def SetAgent(self, pAgent) -> None:
    m_pAgent = CNtlFSMAgent(pAgent)

def GetAgent(self) -> "CNtlFSMAgent":
    return m_pAgent

def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

# #endif
