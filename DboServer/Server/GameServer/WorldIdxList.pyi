# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldIdxList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldIdxList.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_IDX_LIST_H__  (preprocessor? i barely know her)
__WORLD_IDX_LIST_H__ = True

import map  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)
CWorld = object  # forward declaration (python: "what is a forward declaration")

class CWorldIdxList:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AddWorld(self, pWorld) -> "bool": ...
    def RemoveWorld(self, pWorld) -> None: ...

    def GetFirst(self) -> "CWorld": ...
    def GetFirst(self, worldIdx) -> "CWorld": ...
    def GetNext(self) -> "CWorld": ...
    def GetNext(self, worldIdx) -> "CWorld": ...

    def Find(self, pWorld) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    WORLDMAP = std.multimap<TBLIDX, CWorld>
    WORLDVAL = WORLDMAP.value_type

    self.m_worldMap: "WORLDMAP" = None

    # private:  (we are all consenting adults here)

    self.m_iterator: "WORLDMAP.iterator" = None
    self.m_iteratorBeg: "WORLDMAP.iterator" = None
    self.m_iteratorEnd: "WORLDMAP.iterator" = None



# #endif
