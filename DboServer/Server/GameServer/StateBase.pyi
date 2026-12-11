# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/StateBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/StateBase.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BASE_STATE__  (preprocessor? i barely know her)
__SERVER_BASE_STATE__ = True

from NtlCharacter import *  # noqa: F403 (it is fine)

CObjectMsg = object  # forward declaration (python: "what is a forward declaration")

class CStateBase:

    # public:  (we are all consenting adults here)
    def __init__(self, stateID): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None:
        pass
    def OnExit(self) -> None:
        pass
    def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
        return 0
    def OnObjectMsg(self, pObjectMsg) -> "int":
        return 0
    def CanTransition(self, stateID) -> "bool":  #always true except if owner is PC
        return True
    def CopyTo(self, pStateDetail) -> "int":
        return 0
    def CopyFrom(self, pStateDetail) -> None:
        pass
    def IsValidTarget(self) -> "bool":
        return True

    def CopyAspectTo(self, pStateDetail) -> "int":
        return 0
    def CopyAspectFrom(self, pStateDetail) -> None:
        pass
    @abstractmethod
    def GetStateName(self) -> "char": ...

    # public:  (we are all consenting adults here)

    def GetStateID(self) -> "BYTE":
        return self.m_stateID
    def GetPrevStateID(self) -> "BYTE":
        return self.m_prevStateID
    def SetPrevStateID(self, stateID) -> None:
        self.m_prevStateID = stateID
    def GetNextStateID(self) -> "BYTE":
        return self.m_nextStateID
    def SetNextStateID(self, stateID) -> None:
        self.m_nextStateID = stateID
    def GetStateTime(self) -> "DWORD":
        return self.m_dwTime
    def SetStateTime(self, dwTime) -> None:
        self.m_dwTime = dwTime
    def SetFinish(self, bFinish) -> None:
        self.m_bFinish = bFinish
    def IsFinished(self) -> "bool":
        return self.m_bFinish

    # public:  (we are all consenting adults here)

    def SetInitialData(self, pvInitialData) -> None:
        self.m_pvInitialData = pvInitialData
    def ResetInitialData(self) -> None:
        self.m_pvInitialData = None
    def SetReferenceDataForExiting(self, pvReferenceDataForExiting) -> None:
        self.m_pvReferenceDataForExiting = pvReferenceDataForExiting
    def ResetReferenceDataForExiting(self) -> None:
        self.m_pvReferenceDataForExiting = None

    # private:  (we are all consenting adults here)

    self.m_stateID: "BYTE" = None
    self.m_prevStateID: "BYTE" = None
    self.m_nextStateID: "BYTE" = None
    self.m_dwTime: "DWORD" = None
    self.m_bFinish: "bool" = None
    self.m_pvInitialData: "void" = None
    self.m_pvReferenceDataForExiting: "void" = None



# #endif
