# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TimeQuest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TimeQuest.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlTimeQuest import *  # noqa: F403 (it is fine)
from TimeQuestTable import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CTqsAlgoObject = object  # forward declaration (python: "what is a forward declaration")

class CTimeQuest:

    # public:  (we are all consenting adults here)

    def __init__(self, partyid, pTimeQuestTbldat, byDifficulty, byMode): ...
    def __del__(self): ...


    # protected:  (we are all consenting adults here)

    def Initalize(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> "bool": ...  #return true if ends

    def Create(self, pPlayer) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetPartyID(self) -> "PARTYID":
        return m_partyId

    def GetTmqTable(self) -> "sTIMEQUEST_TBLDAT":
        return m_pTimeQuestTbldat

    def GetWorld(self) -> "CWorld":
        return m_pWorld

    def GetTQS(self) -> "CTqsAlgoObject":
        return m_pScript

    def GetMode(self) -> "BYTE":
        return m_ruleInfo.byTimeQuestMode

    def GetState(self) -> "BYTE":
        return m_ruleInfo.sTimeQuestState.byGameState
    def SetState(self, byState) -> None:
        m_ruleInfo.sTimeQuestState.byGameState = byState

    def SetStage(self, byStage) -> None:
        m_ruleInfo.sTimeQuestState.sTimeQuestStage.byStageNumber = byStage

    def SetCountdownStart(self, time) -> None:
        m_timeCountdownStart = time
    def SetCountdownEnd(self, time) -> None:
        m_timeCountdownEnd = time

    def DecreaseCoupon(self) -> None:
        m_byCoupons -= 1
    def GetCoupons(self) -> "BYTE":
        return m_byCoupons

    def UpdateCoupon(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CopyRuleInfoTo(self, pRuleInfo) -> None: ...

    def AddMember(self, player) -> None: ...

    def RemoveMember(self, hHandle) -> None: ...

    def UpdateTmqPoints(self) -> None: ...

    def UpdateTmqFail(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_partyId: "PARTYID" = None

    self.memberCharId = [None] * DBO_TIMEQUEST_MAX_MEMBER_COUNT  # was CHARACTERID[DBO_TIMEQUEST_MAX_MEMBER_COUNT]

    self.m_pTimeQuestTbldat: "sTIMEQUEST_TBLDAT" = None

    self.m_ruleInfo: "sTIMEQUEST_RULE_INFO" = None

    self.m_pWorld: "CWorld" = None

    self.m_pScript: "CTqsAlgoObject" = None

    dict m_mapPlayers

    self.m_dwWaitTime: "DWORD" = None

    self.m_wTmqPoints: "WORD" = None

    self.m_byCoupons: "BYTE" = None

    self.m_timeCountdownStart: "DBOTIME" = None
    self.m_timeCountdownEnd: "DBOTIME" = None

    self.m_dwLeaveTickCount: "DWORD" = None
    self.m_dwExitTickCount: "DWORD" = None
