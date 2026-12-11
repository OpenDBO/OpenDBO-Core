# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActSkyDgn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActSkyDgn.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_SKY_DUNGEON_H_  (preprocessor? i barely know her)
_DBO_SKY_DUNGEON_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSActSkyDgn(CNtlTSAction):
    NTL_TS_DECLARE_RTTI


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eSkyDungeonType: "eTLQ_DUNGEON_TYPE" = None
    self.m_uiSkyDungeonTblIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_SKYDGN

    def GetSkyDungeonType(self) -> "eTLQ_DUNGEON_TYPE": ...
    def SetSkyDungeonType(self, eDungeonType) -> None: ...

    def GetSkyDungeonTblIdx(self) -> "int": ...
    def SetSkyDungeonTblIdx(self, uiTblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetSkyDungeonType(self) -> "eTLQ_DUNGEON_TYPE":
    return m_eSkyDungeonType

def GetSkyDungeonTblIdx(self) -> "int":
    return m_uiSkyDungeonTblIdx

# #endif
