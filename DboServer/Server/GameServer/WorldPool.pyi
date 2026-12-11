# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldPool.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_POOL_H__  (preprocessor? i barely know her)
__WORLD_POOL_H__ = True

import map  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)

CWorld = object  # forward declaration (python: "what is a forward declaration")

class CWorldPool:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...
    def PushWorld(self, tblidx, pWorld) -> "bool": ...

    def PopWorld(self, tblidx) -> "CWorld": ...
    def PopWorld(self, tblidx, worldID) -> "CWorld": ...

    def GetCount(self, tblidx) -> "int": ...
    def GetCount(self) -> "int": ...

    def IsExist(self, tblidx, worldID) -> "bool": ...

    def GetZoneAndCellTotalCount(self, dwZoneCount, dwCellCount) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def FindWorld(self, tblidx, pWorld) -> "bool": ...

    WORLDMAP = std.multimap<TBLIDX, CWorld>
    WORLDVAL = WORLDMAP.value_type

    self.m_worldMap: "WORLDMAP" = None



# #endif
