# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckNPCDead.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckNPCDead.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKNPCDEAD_H_  (preprocessor? i barely know her)
_DBO_TSCHECKNPCDEAD_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


class CDboTSCheckNPCDead(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    vecdef_NPC_INDEX_LIST = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defNPCIndexList: "vecdef_NPC_INDEX_LIST" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...


    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_NPCDEAD

    def GetSizeOfNPCList(self) -> "int": ...
    def GetNPCTableIndex(self, nIdx) -> "int": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    def SetNPCIndexList(self, strNPCIndexList) -> "bool": ...


def GetSizeOfNPCList(self) -> "int":
    return m_defNPCIndexList.size()


def GetNPCTableIndex(self, nIdx) -> "int":
    return m_defNPCIndexList[nIdx]


# #endif
