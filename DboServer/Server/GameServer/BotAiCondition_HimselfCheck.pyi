# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_HimselfCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_HimselfCheck.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTCONDITION_HIMSELFCHECK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTCONDITION_HIMSELFCHECK_H__ = True

from BotAiCondition import *  # noqa: F403 (it is fine)
from AISNodeCondition_HimselfCheck import *  # noqa: F403 (it is fine)

class CBotAiCondition_HimselfCheck(CBotAiCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnEnter(self) -> None: ...
    def OnHalt(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    def Handle_LP(self) -> "int": ...
    def Handle_SkillHit(self) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eCheckType: "CAISNodeCondition_HimselfCheck.eAIS_HIMSELF_CHECKTYPE" = None
    self.m_eValueType: "CAISNodeCondition_HimselfCheck.eAIS_HIMSELF_VALUETYPE" = None
    self.m_fVal: "float" = None
    self.m_dwTime: "DWORD" = None
    self.m_scriptnodeID: "DWORD" = None
    self.m_tblidxSkill = [None] * 10  # was TBLIDX[10]
    self.m_byTblidxSkillCount: "BYTE" = None


# #endif
