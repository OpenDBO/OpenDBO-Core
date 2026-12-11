# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTBudokai.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTBudokai.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTBudokai.h
# Author		: Pee Sangjun
# Copyright		: (주)NTL
# Date			: 2008. 5. 9
# Abstract		: Simulation 천하제일 무도회
#
# Desc          :

# #ifndef __NTL_T_BUDOKAI_H__  (preprocessor? i barely know her)
__NTL_T_BUDOKAI_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from BudokaiTable import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)
from NtlMatch import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CNtlTBudokai(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    def IsBudokaiSeason(self) -> "RwBool": ...
    def SetSeasonCount(self, wSeasonCount) -> None:
        m_wSeasonCount = wSeasonCount
    def GetSeasonCount(self) -> "RwUInt16":
        return m_wSeasonCount

    def GetMainStateInfo(self) -> "sBUDOKAI_UPDATE_STATE_INFO":
        return &m_sStateInfo
    def GetIndividualMatchStateInfo(self) -> "sBUDOKAI_UPDATE_MATCH_STATE_INFO":
        return &m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_INDIVIDIAUL]
    def GetTeamMatchStateInfo(self) -> "sBUDOKAI_UPDATE_MATCH_STATE_INFO":
        return &m_aMatchStateInfo[BUDOKAI_MATCH_TYPE_TEAM]
    def GetBudokaiJoinInfo(self) -> "sBUDOKAI_JOIN_INFO":
        return &m_sJoinInfo

    def GetBudokaiTblData(self, arg1) -> "sBUDOKAI_TBLINFO":
        return m_pBudokaiTblDat

    def GetBudokaiMainState(self) -> "RwUInt8":
        return m_sStateInfo.byState
    def GetBudokaiMainStateNextTime(self) -> "BUDOKAITIME":
        return m_sStateInfo.tmNextStepTime
    def GetBudokaiMainStateRemainTime(self) -> "BUDOKAITIME":
        return m_sStateInfo.tmRemainTime

    # private:  (we are all consenting adults here)
    self.m_wSeasonCount: "RwUInt16" = None  #/< 천하제일 무도회 횟수

    self.m_sStateInfo: "sBUDOKAI_UPDATE_STATE_INFO" = None  #/< MainState
    self.m_aMatchStateInfo = [None] * MAX_BUDOKAI_MATCH_TYPE  # was sBUDOKAI_UPDATE_MATCH_STATE_INFO[MAX_BUDOKAI_MATCH_TYPE]  #/< MatchState

    self.m_sJoinInfo: "sBUDOKAI_JOIN_INFO" = None  #/< 아바타의 천하제일 무도회 관련 정보

    self.m_pBudokaiTblDat: "sBUDOKAI_TBLINFO" = None  # 무도회 테이블

    self.m_fCurrentTime: "RwReal" = None

# #endif// __NTL_T_BUDOKAI_H__
