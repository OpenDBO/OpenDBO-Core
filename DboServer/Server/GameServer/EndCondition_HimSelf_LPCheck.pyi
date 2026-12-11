# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EndCondition_HimSelf_LPCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/EndCondition_HimSelf_LPCheck.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTENDCONDITION_HIMSELFLPCHECK_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTENDCONDITION_HIMSELFLPCHECK_H__ = True

from EndCondition import *  # noqa: F403 (it is fine)
from AISNodeCondition_HimselfCheck import *  # noqa: F403 (it is fine)

class CEndCondition_HimSelf_LPCheck(CEndCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, eValueType, fVal): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...
    def OnExit(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_dwTime: "DWORD" = None
    self.m_eValueType: "CAISNodeCondition_HimselfCheck.eAIS_HIMSELF_VALUETYPE" = None
    self.m_fVal: "float" = None


# #endif
