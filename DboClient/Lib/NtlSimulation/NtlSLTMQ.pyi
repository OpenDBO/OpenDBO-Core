# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLTMQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLTMQ.h` (181 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLTMQ.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			:
# Update		: 10. 29
# Abstract		: Simulation time machine class
#
# Desc         :
#

# #ifndef __NTL_MACHINE_H__  (preprocessor? i barely know her)
__NTL_MACHINE_H__ = True

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# simulation
from NtlSLCommunityAgent import *  # noqa: F403 (it is fine)

sTIMEQUEST_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

dTMQTYPE_NONE = MAX_TIMEQUEST_TYPE

dINVALID_STAGE = -1

class CNtlTMQ(NtlSLCommunityAgent, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    @dataclass  # was a struct
    class sWaitInfo:
        self.pTMQTable: "sTIMEQUEST_TBLDAT" = None  #/< TMQ 테이블
        self.fRemainTime: "RwReal" = None  #/< TMQ 추첨/진입까지 남은 시간
        self.bTeleport: "RwBool" = None  #/< TMQ 추첨이 되어 1회 텔레포트 할 수 있다
        self.hNPCHandle: "SERIAL_HANDLE" = None  #/< TMQ 신청을 한 NPC의 핸들

    @dataclass  # was a struct
    class sTMQRunning:
        self.pTMQTable: "sTIMEQUEST_TBLDAT" = None  #/< TMQ 테이블
        self.byDifficultyFlag: "eTIMEQUEST_DIFFICULTY" = None  #/< 난이도 플래그( eTIMEQUEST_DIFFICULTY_FLAG )
        self.eTimeQuestMode: "eTIMEQUEST_MODE" = None  #/< eTIMEQUEST_MODE

        self.byStage: "RwUInt8" = None
        self.fLimitedTime: "RwReal" = None  #/< 남은 시간
        self.bUpdateTime: "RwBool" = None  #/< 남은 시간 업데이트 여부

        self.fLastDayRecord: "RwReal" = None  #/< 지금까지의 TMQ 최단기록
        self.uiClearTime: "RwUInt32" = None
        self.uiBonusTime: "RwUInt32" = None
        self.bDayRecord: "RwBool" = None
        self.bBestRecord: "RwBool" = None

        # avooo's comment: 진행에 관한 보다 자세한 정보는 SAvatarInfo의 sWORLD_INFO 로 통해서..

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def ClearBoardInfo(self) -> "VOID": ...
    def ClearRunningInfo(self) -> "VOID": ...

    def SetNPCHandle(self, hNPCHandle) -> "VOID": ...

    # TMQ 예약 정보
    def GetTMQTable_for_RegRoom(self) -> "sTIMEQUEST_TBLDAT": ...
    def GetRemainTime_in_Room(self) -> "RwReal": ...
    def CanTMQTeleport(self) -> "RwBool": ...
    def GetNPCHandle(self) -> "SERIAL_HANDLE": ...

    # TMQ 진행 정보
    def SetStage(self, byStage) -> "VOID":
        m_RunningInfo.byStage = byStage

    def GetTMQTable(self) -> "sTIMEQUEST_TBLDAT": ...
    def GetTMQMode(self) -> "eTIMEQUEST_MODE": ...
    def GetDifficult(self) -> "eTIMEQUEST_DIFFICULTY": ...
    def GetRemainTime_in_TMQ(self) -> "RwReal": ...
    def GetStageNum(self) -> "RwUInt8": ...
    def GetLastDayRecord(self) -> "RwReal": ...
    def GetClearTime(self) -> "RwUInt32": ...
    def GetBonusTime(self) -> "RwUInt32": ...
    def IsDayRecord(self) -> "RwBool": ...
    def IsBestRecord(self) -> "RwBool": ...

    def HandleEvents(self, pMsg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def GetNearDifficult(self, tmqTblidx) -> "RwUInt8": ...

    # protected:  (we are all consenting adults here)
    self.m_WaitInfo: "sWaitInfo" = None  #/< 등록후 대기 정보
    self.m_RunningInfo: "sTMQRunning" = None  #/< TMQ 진행 정보

def SetNPCHandle(self, hNPCHandle) -> "VOID":
    m_WaitInfo.hNPCHandle = hNPCHandle

def GetTMQTable_for_RegRoom(self) -> "sTIMEQUEST_TBLDAT":
    return m_WaitInfo.pTMQTable

def GetRemainTime_in_Room(self) -> "RwReal":
    return m_WaitInfo.fRemainTime

def CanTMQTeleport(self) -> "RwBool":
    return m_WaitInfo.bTeleport

def GetNPCHandle(self) -> "SERIAL_HANDLE":
    return m_WaitInfo.hNPCHandle

def GetTMQTable(self) -> "sTIMEQUEST_TBLDAT":
    return m_RunningInfo.pTMQTable

def GetTMQMode(self) -> "eTIMEQUEST_MODE":
    return m_RunningInfo.eTimeQuestMode

def GetDifficult(self) -> "eTIMEQUEST_DIFFICULTY":
    return m_RunningInfo.byDifficultyFlag

def GetRemainTime_in_TMQ(self) -> "RwReal":
    return m_RunningInfo.fLimitedTime

def GetStageNum(self) -> "RwUInt8":
    return m_RunningInfo.byStage

def GetLastDayRecord(self) -> "RwReal":
    return m_RunningInfo.fLastDayRecord

def GetClearTime(self) -> "RwUInt32":
    return m_RunningInfo.uiClearTime

def GetBonusTime(self) -> "RwUInt32":
    return m_RunningInfo.uiBonusTime

def IsDayRecord(self) -> "RwBool":
    return m_RunningInfo.bDayRecord

def IsBestRecord(self) -> "RwBool":
    return m_RunningInfo.bBestRecord

# #endif
