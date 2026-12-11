# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiController.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_CONTROLLER_H__  (preprocessor? i barely know her)
__AI_DBOG_CONTROLLER_H__ = True

from ObjectController import *  # noqa: F403 (it is fine)
from CheckupEndCondition import *  # noqa: F403 (it is fine)

CBotAiState = object  # forward declaration (python: "what is a forward declaration")
CBotAiState_Fight = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CBotAiController(CObjectController):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    def OnObjectMsg(self, pObjMsg) -> "int": ...


    # public:  (we are all consenting adults here)

    def ChangeAiState(self, pAiState) -> "bool": ...
    def AddAiState(self, pAiState) -> "bool": ...

    def RemoveAllControlState(self) -> None: ...
    def DestroyAllControlState(self) -> None: ...

    def AllStop(self) -> None: ...

    def GetCurrentState(self) -> "CBotAiState": ...
    def GetCurrentStateID(self) -> "int": ...
    def IsCurrentStateID(self, id) -> "bool": ...

    def GetContolObject(self) -> "CNpc":
        return m_pControlObject

    def SetControlBlock(self, bBlock) -> None: ...
    def IsControlStateBlocked(self) -> "bool": ...
    def SetNextAiState(self, pNextAiState) -> None: ...
    def IsEmptyNextControlState(self) -> "bool": ...
    def ChangeControlState_Idle(self) -> "bool": ...
    def ChangeControlState_Enter(self) -> "bool": ...
    def ChangeControlState_Spawn(self) -> "bool": ...
    def ChangeControlState_Leave(self) -> "bool": ...
    def ChangeControlState_Faint(self) -> "bool": ...
    def ChangeControlState_Despawn(self) -> "bool": ...
    def ChangeControlState_Teleporting(self, worldId, worldTblidx, rvNewLoc, rvNewDir) -> "bool": ...
    def AddControlState_Fight(self, hTarget) -> "bool": ...
    def AddControlState_BattleScene(self, tblidxBattleScript, dwBSFlowNodeIndex) -> "bool": ...

    def GetCheckupEndCondition(self) -> "CCheckupEndCondition":
        return &m_cCheckupEndCondition
    def GetFightState(self) -> "CBotAiState_Fight": ...



    # private:  (we are all consenting adults here)

    self.m_pControlObject: "CNpc" = None
    self.m_bControlBlock: "bool" = None
    self.m_cAddStateList: "CNtlLinkList" = None
    self.m_pNextAiState: "CBotAiState" = None
    self.m_controlStateStack: "CNtlLinkList" = None

    self.m_cCheckupEndCondition: "CCheckupEndCondition" = None

    self.m_dwSumDelayTick: "DWORD" = None



# #endif
