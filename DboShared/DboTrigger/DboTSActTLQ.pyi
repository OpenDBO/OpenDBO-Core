# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTLQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActTLQ.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TLQ_H_  (preprocessor? i barely know her)
_DBO_TLQ_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActTLQ(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eDungeonType: "eTLQ_DUNGEON_TYPE" = None
    self.m_uiDungeonTblIdx: "int" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_TLQ

    def GetDungeonType(self) -> "eTLQ_DUNGEON_TYPE": ...
    def SetDungeonType(self, eDungeonType) -> None: ...

    def GetDungeonTblIdx(self) -> "int": ...
    def SetDungeonTblIdx(self, uiTblIdx) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetDungeonType(self) -> "eTLQ_DUNGEON_TYPE":
    return m_eDungeonType

def GetDungeonTblIdx(self) -> "int":
    return m_uiDungeonTblIdx


# #endif
