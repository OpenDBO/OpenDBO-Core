# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/RankBattleTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/RankBattleTable.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#last update 1.12.2014
from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)


DBO_MAX_LENGTH_RANKBATTLE_CAMERA_NAME = 32
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# #pragma pack(push, 4)
@dataclass  # was a struct
class sRANKBATTLE_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    self.byRuleType: "BYTE" = None  # Game rule eGAMERULE_TYPE
    self.byBattleMode: "BYTE" = None  # Battle Type 0 = Individual, 1 = party

    self.byMatchType: "BYTE" = None  #always 0 except at tblidx 2032 its 1

    self.wszName = [None] * DBO_RANKBATTLE_NAME_LENGTH + 1  # was WCHAR[ DBO_RANKBATTLE_NAME_LENGTH + 1 ]
    self.worldTblidx: "TBLIDX" = None  # World_Table Index
    self.needItemTblidx: "TBLIDX" = None  # Items necessary for entry
    self.dwZenny: "DWORD" = None  # Zeni needed to enter
    self.byMinLevel: "BYTE" = None  # Minimum level
    self.byMaxLevel: "BYTE" = None  # Maximum level
    self.byBattleCount: "BYTE" = None  # Stages Count

    self.dwWaitTime: "DWORD" = None  # It enters standby time
    self.dwDirectionTime: "DWORD" = None  # Directing time
    self.dwMatchReadyTime: "DWORD" = None  # Match preparation time
    self.dwStageReadyTime: "DWORD" = None  # Stage preparation time
    self.dwStageRunTime: "DWORD" = None  # Stage game time
    self.dwStageFinishTime: "DWORD" = None  # Stage end time
    self.dwMatchFinishTime: "DWORD" = None  # Played Time
    self.dwBossDirectionTime: "DWORD" = None  # I produced particles
    self.dwBossKillTime: "DWORD" = None  # I'm particles hunting time
    self.dwBossEndingTime: "DWORD" = None  # Cleanup Time
    self.dwEndTime: "DWORD" = None  # End

    self.chScoreKO: "char" = None  # KO승시 점수
    self.chScoreOutOfArea: "char" = None  # 장외승시 점수
    self.chScorePointWin: "char" = None  # 판정승시 점수
    self.chScoreDraw: "char" = None  # 비겼을시 점수
    self.chScoreLose: "char" = None  # 패배시 점수

    self.chResultExcellent: "char" = None  # 경기 결과 출력,  >= chResultExcellent
    self.chResultGreate: "char" = None  # 경기 결과 출력,  < chResultExcellent, >= chResultGreate
    self.chResultGood: "char" = None  # 경기 결과 출력,  < chResultGreate, >= chResultDraw
    self.chResultDraw: "char" = None  # 경기 결과 출력,  == chResultDraw
    self.chResultLose: "char" = None  # 경기 결과 출력,  == chResultLost

    self.chBonusPerfectWinner: "char" = None  # 완승으로 연승했을 경우 추가 점수
    self.chBonusNormalWinner: "char" = None  # 일반적인 연승을 했을때의 추가 점수

    #new
    self.wszBGMName = [None] * DBO_RANKBATTLE_MAX_BGM_NAME + 1  # was WCHAR[ DBO_RANKBATTLE_MAX_BGM_NAME + 1 ]
    self.byDayEntryNum: "BYTE" = None
    self.bOutSizeAble: "bool" = None
    self.szCameraName = [None] * DBO_MAX_LENGTH_RANKBATTLE_CAMERA_NAME + 1  # was char[ DBO_MAX_LENGTH_RANKBATTLE_CAMERA_NAME + 1 ]
    self.dwInfoIndex: "DWORD" = None
    self.dwStateMinClearTime: "DWORD" = None

    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CRankBattleTable(CTable):
    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Create(self, dwCodePage) -> "bool": ...

    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def FindData(self, tblidx) -> "sTBLDAT": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def GetSheetListInWChar(self) -> "WCHAR":
        return &m_pwszSheetList[0]

    def AllocNewTable(self, pwszSheetName, dwCodePage) -> None: ...

    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # protected:  (we are all consenting adults here)

    self.m_pwszSheetList = [None] * 0  # was WCHAR[]
