# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ContainerActionPatternUnit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ContainerActionPatternUnit.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTAINER_ACTIONPATTERN_UNIT__  (preprocessor? i barely know her)
__SERVER_CONTAINER_ACTIONPATTERN_UNIT__ = True


from ActionPatternUnit import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

class CContainerActionPatternUnit:
    ACTIONPATTERN_VECTOR = list
    ACTIONPATTERN_ITER = ACTIONPATTERN_VECTOR.iterator
    ACTIONPATTERN_VALUE = ACTIONPATTERN_VECTOR.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, actionpatternTblID, nActionPatternFieldSize) -> "bool": ...
    def Destroy(self) -> None: ...

    def AddActionPattern(self, pActionUnit) -> "bool": ...

    def GetActionPattern(self, apField) -> "CActionPatternUnit": ...

    def DeleteActionPattern(self, apField) -> "bool": ...

    def AllDeleteActionPattern(self) -> None: ...

    def GetCount(self) -> "int": ...

    def GetTblIdx(self) -> "TBLIDX": ...

    self.m_bIsDestroy: "bool" = None

    # private:  (we are all consenting adults here)

    self.m_vecActionPattern: "ACTIONPATTERN_VECTOR" = None

    self.m_actionpatternTblIdx: "TBLIDX" = None


# #endif
