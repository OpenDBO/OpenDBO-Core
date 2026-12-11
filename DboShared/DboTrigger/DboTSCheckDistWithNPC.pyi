# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckDistWithNPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckDistWithNPC.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKDISTWITHNPC_H_  (preprocessor? i barely know her)
_DBO_TSCHECKDISTWITHNPC_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSCheckDistWithNPC(CNtlTSCond):
    NTL_TS_DECLARE_RTTI


    # Declarations
    # public:  (we are all consenting adults here)
    vecdef_NPC_INDEX_LIST = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fDistance: "float" = None
    self.m_defNPCIndexList: "vecdef_NPC_INDEX_LIST" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_DIST_WITH_NPC

    def GetDistance(self) -> "float": ...
    def SetDistance(self, fDist) -> None: ...

    def GetSizeOfNPCList(self) -> "int": ...
    def GetNPCTableIndex(self, nIdx) -> "int": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    def SetNPCIndexList(self, strNPCIndexList) -> "bool": ...


def GetDistance(self) -> "float":
    return m_fDistance


def SetDistance(self, fDist) -> None:
    m_fDistance = fDist


def GetSizeOfNPCList(self) -> "int":
    return m_defNPCIndexList.size()


def GetNPCTableIndex(self, nIdx) -> "int":
    return m_defNPCIndexList[nIdx]


# #endif
