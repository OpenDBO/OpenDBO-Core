# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EndCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/EndCondition.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTENDCONDITION_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTENDCONDITION_H__ = True

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CEndCondition:

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, lpszControlName): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    @abstractmethod
    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    @abstractmethod
    def OnExit(self) -> None: ...

    def GetBot(self) -> "CNpc":
        return m_pBot
    def GetEndConditionName(self) -> "char":
        return m_lpszEndConditionName

    # private:  (we are all consenting adults here)

    self.m_pBot: "CNpc" = None
    self.m_lpszEndConditionName: "char" = None


# #endif
