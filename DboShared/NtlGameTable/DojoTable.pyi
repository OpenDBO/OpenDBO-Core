# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DojoTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/DojoTable.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	DojoTable.h
#
#	Begin		:	2008-12-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Chung,DooSup ( mailto:john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

DOJO_MAX_UPGRADE_OBJECT_COUNT = 4
DOJO_MAX_REWARD_TYPE_COUNT = 5

@dataclass  # was a struct
class sDOJO_REWARD:
    self.dwGetPoint: "DWORD" = None
    self.byGetRock: "BYTE" = None
#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
# #pragma pack(push, 4)
@dataclass  # was a struct
class sDOJO_TBLDAT(sTBLDAT):
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    self.zoneTblidx: "TBLIDX" = None  # WorldTable Index
    self.objectTblidx = [None] * DOJO_MAX_UPGRADE_OBJECT_COUNT  # was TBLIDX[DOJO_MAX_UPGRADE_OBJECT_COUNT]
    self.mapName: "TBLIDX" = None  # town name textalltblidx
    self.byReceiveHour: "BYTE" = None  # 신청대기시작시간
    self.byReceiveMinute: "BYTE" = None  # 신청대기시작분
    self.byRepeatType: "BYTE" = None  # 신청대기 상태 반복 방식 eDBO_DOJO_REPEAT_TYPE
    self.byRepeatTime: "BYTE" = None  # 신청대기상태의 시작이 반복되는 일정 시간 -> 반복타입이 시간일경우만 사용
    self.wWeekBitFlag: "WORD" = None  # 신청대기 시작 요일 -> 월수금 일주일에 일정한날 eDBO_DOJO_WEEK_BITFLAG
    self.byReceiveDuration: "BYTE" = None  # 시작시간에서 신청가능한 시간 분 예 30분
    self.byRejectDuration: "BYTE" = None  # 시작시간 기준 거부가능한 시간 분 예 20분
    self.byStandbyDuration: "BYTE" = None  # 쟁탈전 준비상태의 시작부터 종료되는 기간 분 예 20분
    self.byInitialDuration: "BYTE" = None  # 쟁탈전 준비상태 종료 시점부터 도장 초기화 상태가 종료되는 기간 예 7분
    self.byReadyDuration: "BYTE" = None  # 초기화상태 종료 시간 예3분
    self.byBattleDuration: "BYTE" = None  # 쟁탈전 시작후 완료까지의 최대 시간
    self.dwReceivePoint: "DWORD" = None
    self.dwReceiveZenny: "DWORD" = None
    self.controllerTblidx: "TBLIDX" = None
    self.dwBattlePointGoal: "DWORD" = None
    self.dwBattlePointGet: "DWORD" = None
    self.dwBattlePointCharge: "DWORD" = None
    self.dwChargePointGoal: "DWORD" = None
    self.dwChargeTime: "DWORD" = None
    self.dwChageTimePoint: "DWORD" = None
    self.rockTblidx: "TBLIDX" = None
    self.asRawrd = [None] * DOJO_MAX_REWARD_TYPE_COUNT  # was sDOJO_REWARD[DOJO_MAX_REWARD_TYPE_COUNT]


    # protected:  (we are all consenting adults here)

    def GetDataSize(self) -> "int":
        return len(*self) - len(void*)
# #pragma pack(pop)

#-----------------------------------------------------------------------------------
#
#-----------------------------------------------------------------------------------
class CDojoTable(CTable):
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

    def GetDojoData(self) -> "sTBLDAT": ...

    def IsWorldDojo(self, worldIdx) -> "bool": ...

    def GetTblidxByWorldIdx(self, worldIdx) -> "TBLIDX": ...

    def GetDojoByMapName(self, mapname) -> "sDOJO_TBLDAT": ...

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
