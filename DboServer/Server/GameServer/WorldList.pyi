# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldList.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_LIST_H__  (preprocessor? i barely know her)
__WORLD_LIST_H__ = True

import map  # surely this is on PyPI
from NtlSharedType import *  # noqa: F403 (it is fine)
CWorld = object  # forward declaration (python: "what is a forward declaration")

class CWorldList:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AddWorld(self, pWorld) -> "bool": ...
    def RemoveWorld(self, pWorld) -> None: ...

    def FindWorld(self, worldID) -> "CWorld": ...
    def GetFirst(self) -> "CWorld": ...
    def GetNext(self) -> "CWorld": ...

    def GetCount(self) -> "int": ...

    # protected:  (we are all consenting adults here)

    WORLDMAP = dict
    WORLDVAL = WORLDMAP.value_type

    self.m_worldMap: "WORLDMAP" = None

    # private:  (we are all consenting adults here)

    self.m_iterator: "WORLDMAP.iterator" = None



# #endif
