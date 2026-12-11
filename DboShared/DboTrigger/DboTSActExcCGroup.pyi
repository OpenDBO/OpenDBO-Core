# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActExcCGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActExcCGroup.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTEXCCGROUP_H_  (preprocessor? i barely know her)
_DBO_TSACTEXCCGROUP_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Execute Client Group


class CDboTSActExcCGroup(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bReg: "bool" = None
    self.m_tgExcCGID: "NTL_TS_TG_ID" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_EXC_C_GROUP

    def IsRegister(self) -> "bool": ...

    def GetExcuteClientTSGroupID(self) -> "NTL_TS_TG_ID": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

def IsRegister(self) -> "bool":
    return m_bReg

def GetExcuteClientTSGroupID(self) -> "NTL_TS_TG_ID":
    return m_tgExcCGID


# #endif
