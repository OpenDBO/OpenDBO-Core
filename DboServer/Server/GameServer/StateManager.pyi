# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/StateManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/StateManager.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_STATE_MANAGER__  (preprocessor? i barely know her)
__SERVER_STATE_MANAGER__ = True

from ConditionState.h_.._HERE___include_StateBase import *  # noqa: F403 (it is fine)

CCharState = object  # forward declaration (python: "what is a forward declaration")
CAspectState = object  # forward declaration (python: "what is a forward declaration")

CCharacter = object  # forward declaration (python: "what is a forward declaration")
CObjectMsg = object  # forward declaration (python: "what is a forward declaration")

class CStateManager:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pParentRef, eAirState) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetCharStateInstance(self, stateID) -> "CCharState": ...
    def GetAspectInstance(self, stateID) -> "CAspectState": ...
    def GetConditionInstance(self, stateID) -> "CConditionState": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # public:  (we are all consenting adults here)

    def ChangeCharState(self, stateID, pvInitialData, bUpdate) -> "bool": ...
    def CanCharStateTransition(self, stateID) -> "bool": ...

    def GetCharStateID(self) -> "BYTE": ...

    def GetCharStateTime(self) -> "DWORD": ...

    def IsCharState(self, stateID) -> "bool": ...

    def GetCharState(self) -> "CCharState": ...

    def ChangeAspectState(self, stateID, pvInitialData, bUpdate) -> "bool": ...

    def GetAspectStateID(self) -> "BYTE": ...

    def AddConditionState(self, stateID, pvInitialData, bUpdate) -> "bool": ...
    def RemoveConditionState(self, stateID, pvReferenceDataForExiting, bUpdate) -> "bool": ...
    def AddConditionFlags(self, qwCharConditionFlag, bUpdate) -> "bool": ...
    def RemoveConditionFlags(self, qwCharConditionFlag, bUpdate) -> "bool": ...
    def IsCharCondition(self, stateID) -> "bool": ...

    def GetConditionState(self) -> "QWORD":
        return self.m_qwConditionFlag
    def SetConditionState(self, qwConditionFlag) -> None:
        self.m_qwConditionFlag = qwConditionFlag

    def IsValidTarget(self, dwNoCheckStateFlag) -> "bool": ...

    def OnObjectMsg(self, pObjectMsg) -> "int": ...

    def CopyTo(self, pCharState) -> "int": ...
    def CopyFrom(self, pCharState) -> "bool": ...

    def CopyAspectTo(self, pAspectState) -> "int": ...
    def CopyAspectFrom(self, pAspectState) -> None: ...

    def GetAirState(self) -> "eAIR_STATE":
        return self.m_eAirState
    def SetAirState(self, eAirState) -> None:
        self.m_eAirState = eAirState


    # private:  (we are all consenting adults here)

    def RegisterState(self, pState) -> None: ...
    def RegisterAspectState(self, pState) -> None: ...
    def RegisterConditionState(self, pState) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_pParentRef: "CCharacter" = None

    # private:  (we are all consenting adults here)

    self.m_pCharState: "CCharState" = None
    self.m_pAspectState: "CAspectState" = None
    self.m_qwConditionFlag: "QWORD" = None
    self.m_eAirState: "eAIR_STATE" = None
    self.m_apConditionState = [None] * CHARCONDITION_COUNT  # was CConditionState[CHARCONDITION_COUNT]


    self.m_apStateInstance = [None] * CHARSTATE_COUNT  # was CCharState[CHARSTATE_COUNT]
    self.m_apAspectStateInstance = [None] * ASPECTSTATE_COUNT  # was CAspectState[ASPECTSTATE_COUNT]
    self.m_apConditionStateInstance = [None] * CHARCONDITION_COUNT  # was CConditionState[CHARCONDITION_COUNT]


# #endif
