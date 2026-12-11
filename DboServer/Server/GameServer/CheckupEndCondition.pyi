# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CheckupEndCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CheckupEndCondition.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_CHECKUPENDCONDITION_H__  (preprocessor? i barely know her)
__AI_DBOG_CHECKUPENDCONDITION_H__ = True

from ControlStateEx import *  # noqa: F403 (it is fine)

CEndCondition = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CCheckupEndCondition:
    ENDCONDITION_MAP = dict
    self.ENDCONDITION_VALUE: "ENDCONDITION_MAP.value_type" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    eSTATUS = CControlState.eSTATUS

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...
    def Destroy(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> None: ...

    def AddEndCondition(self, aisnodeID, pEndCondition) -> "bool": ...
    def UpdateEndCondition(self, aisnodeID, pEndCondition) -> "bool": ...

    def GetEndCondition(self, aisnodeID) -> "CEndCondition": ...

    def DeleteEndCondition(self, aisnodeID) -> "bool": ...
    def AllDeleteEndCondition(self) -> None: ...

    self.m_mapEndCondition: "ENDCONDITION_MAP" = None

    # private:  (we are all consenting adults here)

    self.m_pBot: "CNpc" = None


# #endif
