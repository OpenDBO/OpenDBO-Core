# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeCondition_HimselfCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeCondition_HimselfCheck.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_CONDITION_HIMSELFCHECK__  (preprocessor? i barely know her)
__SERVER_AISONODE_CONDITION_HIMSELFCHECK__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CAISNodeCondition_HimselfCheck(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...

    class eMAXCOUNT_HIMSELF(IntEnum):
        MAX_COUNT_HIMSELF_SKILLHIT = 0xA

    class eAIS_HIMSELF_CHECKTYPE(IntEnum):
        AIS_EVENT_CHECKTYPE_LP = auto()
        AIS_EVENT_CHECKTYPE_SKILLHIT = auto()
        MAX_AIS_HIMSELF_CHECKTYPE = auto()
        INVALID_AIS_HIMSELF_CHECKTYPE = auto()

    class eAIS_HIMSELF_VALUETYPE(IntEnum):
        AIS_EVENT_VALUETYPE_PERCENT = auto()
        AIS_EVENT_VALUETYPE_SKILLTBLIDX = auto()
        MAX_AIS_HIMSELF_VALUETYPE = auto()
        INVALID_AIS_HIMSELF_VALUETYPE = auto()


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...


    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool":
        return True

    # public:  (we are all consenting adults here)

    self.m_eCheckType: "eAIS_HIMSELF_CHECKTYPE" = None

    self.m_eValueType: "eAIS_HIMSELF_VALUETYPE" = None

    self.m_fVal: "float" = None

    self.m_tblidxSkill = [None] * 10  # was TBLIDX[10]

    self.m_byTblidxSkillCount: "BYTE" = None




# #endif
