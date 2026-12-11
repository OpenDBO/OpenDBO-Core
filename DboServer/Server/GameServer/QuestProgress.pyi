# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/QuestProgress.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/QuestProgress.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from DboTSCore import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWpsAlgoObject = object  # forward declaration (python: "what is a forward declaration")

class CQuestProgress:

    # public:  (we are all consenting adults here)

    def __init__(self, pOwner): ...
    def __init__(self, pOwner, tId, tcId, bySlot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def TickProcess(self, dwTickDiff) -> None: ...


    # public:  (we are all consenting adults here)

    def SetProgressInfo(self, pProgress) -> None:
        memcpy(m_QuestProgressInfo, pProgress, len(sPROGRESS_QUEST_INFO))

    def GetQuestID(self) -> "QUESTID":
        return m_QuestProgressInfo.tId

    def GetProgressInfo(self) -> "sPROGRESS_QUEST_INFO":
        return &m_QuestProgressInfo

    def SetFailOnDeath(self, bFlag) -> None:
        m_bFailOnDeath = bFlag
    def GetFailOnDeath(self) -> "bool":
        return m_bFailOnDeath

    def SetFailOnLogout(self, bFlag) -> None:
        m_bFailOnPlayerLogout = bFlag
    def IsFailOnLogout(self) -> "bool":
        return m_bFailOnPlayerLogout

    def SetTimer(self, pAct, nSlot) -> None:
        m_pQuestTimer[nSlot] = pAct
    def GetTimer(self, nSlot) -> "CDboTSActETimerS":
        return m_pQuestTimer[nSlot]

    def SetWpsScriptID(self, dwWpsScript) -> None:
        m_dwWpsScript = dwWpsScript
    def GetWpsScriptID(self) -> "DWORD":
        return m_dwWpsScript

    def IsInProgressState(self) -> "bool": ...

    def UpdateQuestObjectItem(self, ItemTblidx, byCount) -> "WORD": ...


    # public:  (we are all consenting adults here)

    def OnPlayerDied(self) -> None: ...
    def OnWpsFailed(self) -> None: ...

    # public:  (we are all consenting adults here)

    def RunGroup(self, gId) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_QuestProgressInfo: "sPROGRESS_QUEST_INFO" = None

    self.m_pOwner: "CPlayer" = None

    self.m_bFailOnDeath: "bool" = None  #Should quest fail when player die

    self.m_bFailOnPlayerLogout: "bool" = None  #Quest fails when logout?

    self.m_pQuestTimer = [None] * sEXCEPT_TIMER_SLOT.eTIMER_SLOT_MAX  # was CDboTSActETimerS[sEXCEPT_TIMER_SLOT::eTIMER_SLOT_MAX]  #if timer end then TS group X will be executed

    self.m_dwWpsScript: "DWORD" = None
