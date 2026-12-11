# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActPIDgn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActPIDgn.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_PARTY_INSTANCE_DUNGEON_H_  (preprocessor? i barely know her)
_DBO_PARTY_INSTANCE_DUNGEON_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActPIDgn(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eDungeonType: "ePARTY_DUNGEON_TYPE" = None
    self.m_uiNormalDungeonTblIdx: "int" = None
    self.m_uiHardDungeonTblIdx: "int" = None

    self.m_uiRDungeonTblIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_PIDGN

    def GetDungeonType(self) -> "ePARTY_DUNGEON_TYPE": ...
    def SetDungeonType(self, eDungeonType) -> None: ...

    def GetNormalDungeonTblIdx(self) -> "int": ...
    def SetNormalDungeonTblIdx(self, uiTblIdx) -> None: ...

    def GetHardDungeonTblIdx(self) -> "int": ...
    def SetHardDungeonTblIdx(self, uiTblIdx) -> None: ...

    def GetRDungeonTblIdx(self) -> "int": ...
    def SetRDungeonTblIdx(self, uiTblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetDungeonType(self) -> "ePARTY_DUNGEON_TYPE":
    return m_eDungeonType

def GetNormalDungeonTblIdx(self) -> "int":
    return m_uiNormalDungeonTblIdx


def GetHardDungeonTblIdx(self) -> "int":
    return m_uiHardDungeonTblIdx

def GetRDungeonTblIdx(self) -> "int":
    return m_uiRDungeonTblIdx

# #endif
