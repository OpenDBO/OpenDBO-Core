# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Quest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Quest.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from QuestProgress import *  # noqa: F403 (it is fine)
from ControlScriptEventMap import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CTriggerObject = object  # forward declaration (python: "what is a forward declaration")
sOBJTRIGGER = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")

class CQuest:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, player) -> None: ...

    def UpdateQuestEvt(self, SourceTblidx) -> None: ...

    def Update(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def GetFreeSlotID(self) -> "BYTE": ...
    def RemoveSlotID(self, bySlot) -> None: ...

    def GetEventMap(self) -> "CControlScriptEventMap":
        return &m_cEventMap

    # public:  (we are all consenting adults here)

    def SaveQuestProgress(self) -> None: ...

    #//////////////////////////////////////////////////////////////////////////////////

    #QUEST IN PROGRESS

    # public:  (we are all consenting adults here)

    def CountQuestsInProgress(self) -> "BYTE":
        return m_pMapQuestInProgress.size()

    # public:  (we are all consenting adults here)

    def StartQuest(self, tId, tcId) -> "CQuestProgress": ...
    def EraseQuest(self, qId) -> None: ...

    def StartQuest(self, questinfo) -> None: ...


    def GetQuestProgressInfo(self, tId) -> "sPROGRESS_QUEST_INFO": ...

    def GetQuestProgress(self, tId) -> "CQuestProgress": ...


    def ProgressTsEntity(self, pEntity, tId, pQuestProgress, pTrigger=None) -> "WORD": ...

    def CanStoreQuestInDatabase(self, tId) -> "bool": ...

    def IsDungeonQuestID(self, tId) -> "bool": ...

    def PlayerDied(self) -> None: ...

    def WpsFailed(self, dwWpsIndex) -> None: ...

    def LeaveWorld(self, bLogout=False, bLeaveTMQ=False) -> None: ...

    def ResetQuestRange(self, tMin, tMax) -> None: ...  # drop and forget the quests tMin <= id < tMax, e.g. the system quests of a repeatable dungeon

    def CheckQuestCounter(self, tId) -> "bool": ...

    def UpdateQuestCounter(self, bIncrease, tId) -> None: ...


    # private:  (we are all consenting adults here)

    dict m_pMapQuestInProgress

    self.m_byLastSlot: "BYTE" = None
    self.m_vSlotVec: "list" = None

    self.m_vErasedDungeonQuestIDs: "list" = None

    self.m_byGeneralQuestsCount: "BYTE" = None

    self.m_bySpecialQuestsCount: "BYTE" = None


    #COMPLETE QUEST
    # private:  (we are all consenting adults here)

    self.m_stCQInfo: "sCOMPLETE_QUEST_INFO" = None

    # public:  (we are all consenting adults here)

    def SetQuestCompleteInfo(self, stCQInfo) -> None: ...
    def HasBeenClearQuest(self, tId) -> "bool": ...
    def SetClearQuest(self, tId) -> None: ...
    def UnsetClearQuest(self, tId) -> None: ...
    def GetClearQuestCount(self) -> "DWORD": ...


    #QUEST INVENTORY
    # private:  (we are all consenting adults here)

    TQuestSet = set

    self.setQuestItems: "TQuestSet" = None

    # public:  (we are all consenting adults here)

    def QuestInventoryCount(self) -> "BYTE":
        return setQuestItems.size()

    def AddQuestItemData(self, data) -> None: ...
    def AddQuestItemData(self, itemid, count, pos) -> None: ...
    def RemQuestItemData(self, byPos) -> None: ...
    def GetQuestItemData(self, byPos) -> "sQUESTITEM_DATA": ...
    def GetQuestItemData(self, ItemTblidx) -> "sQUESTITEM_DATA": ...

    def GetFreeQuestInvPos(self) -> "BYTE": ...
    def ReturnItemPos(self, ItemTblidx) -> "BYTE": ...

    #Create,Delete quest item
    def CreateQuestItem(self, ItemTblidx, byCount) -> "bool": ...
    def DeleteQuestItem(self, byPos) -> None: ...
    def DeleteQuestItem(self, ItemTblidx, nCount) -> None: ...
    def MoveQuestItem(self, byPos, byNewPos) -> None: ...


    def UpdateQuestObjectItemEvt(self, qId, ItemTblidx, byCount) -> "WORD": ...


    # RANDOM TRIGGER SYSTEM FUNCTIONS

    def CheckQuestItem(self, checktype, haveCnt, needCnt) -> "bool": ...
    def UnequipAndDeleteQuestItem(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pkOwner: "CPlayer" = None

    self.m_cEventMap: "CControlScriptEventMap" = None
