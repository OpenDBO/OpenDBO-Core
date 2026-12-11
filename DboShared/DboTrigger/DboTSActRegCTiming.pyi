# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActRegCTiming.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActRegCTiming.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTREGCTIMING_H_  (preprocessor? i barely know her)
_DBO_TSACTREGCTIMING_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Register client timing


class CDboTSActRegCTiming(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bReg: "bool" = None

    self.m_uiTimingFlags: "int" = None  # eREG_C_TIMING
    self.m_sMobClick: "sREG_C_TIMING_DATA_MOB_CLICK" = None
    self.m_sNPCClick: "sREG_C_TIMING_DATA_NPC_CLICK" = None
    self.m_sObjClick: "sREG_C_TIMING_DATA_OBJ_CLICK" = None
    self.m_sEnterRgn: "sREG_C_TIMING_DATA_ENTER_RGN" = None
    self.m_sGetQItem: "sREG_C_TIMING_DATA_GET_QITEM" = None

    self.m_eExcuteType: "eREG_C_TIMING_EXCUTE_TYPE" = None
    self.m_uExcuteData: "uREG_C_TIMING_EXCUTE_DATA" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_REG_C_TIMING

    def IsRegisteMode(self) -> "bool": ...

    def GetFlags(self) -> "int": ...
    def GetMobClickData(self) -> "sREG_C_TIMING_DATA_MOB_CLICK": ...
    def GetNPCClickData(self) -> "sREG_C_TIMING_DATA_NPC_CLICK": ...
    def GetObjClickData(self) -> "sREG_C_TIMING_DATA_OBJ_CLICK": ...
    def GetEnterRgnData(self) -> "sREG_C_TIMING_DATA_ENTER_RGN": ...
    def GetGetQItemData(self) -> "sREG_C_TIMING_DATA_GET_QITEM": ...

    def GetExcuteType(self) -> "eREG_C_TIMING_EXCUTE_TYPE": ...
    def GetExcuteData(self) -> "uREG_C_TIMING_EXCUTE_DATA": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

def IsRegisteMode(self) -> "bool":
    return m_bReg

def GetFlags(self) -> "int":
    return m_uiTimingFlags

def GetMobClickData(self) -> "sREG_C_TIMING_DATA_MOB_CLICK":
    return m_sMobClick

def GetNPCClickData(self) -> "sREG_C_TIMING_DATA_NPC_CLICK":
    return m_sNPCClick

def GetObjClickData(self) -> "sREG_C_TIMING_DATA_OBJ_CLICK":
    return m_sObjClick

def GetEnterRgnData(self) -> "sREG_C_TIMING_DATA_ENTER_RGN":
    return m_sEnterRgn

def GetGetQItemData(self) -> "sREG_C_TIMING_DATA_GET_QITEM":
    return m_sGetQItem

def GetExcuteType(self) -> "eREG_C_TIMING_EXCUTE_TYPE":
    return m_eExcuteType

def GetExcuteData(self) -> "uREG_C_TIMING_EXCUTE_DATA":
    return m_uExcuteData


# #endif
