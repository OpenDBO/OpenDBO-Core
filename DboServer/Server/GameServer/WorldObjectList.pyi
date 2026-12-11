# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldObjectList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldObjectList.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_OBJECT_LIST_H__  (preprocessor? i barely know her)
__WORLD_OBJECT_LIST_H__ = True

from WorldObjectLinker import *  # noqa: F403 (it is fine)


class CWorldObjectList:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Add(self, pObjectLinker) -> "bool": ...
    def Remove(self, pObjectLinker) -> "bool": ...

    def GetFirst(self, objType) -> "CSpawnObject": ...

    def GetNext(self, pSpawnObject) -> "CSpawnObject": ...
    def GetNext(self, pObjectLinker) -> "CSpawnObject": ...

    def GetPrev(self, pSpawnObject) -> "CSpawnObject": ...
    def GetPrev(self, pObjectLinker) -> "CSpawnObject": ...

    def GetObjCount(self, objType) -> "int": ...
    def GetObjMaxCount(self, objType) -> "int": ...


    # private:  (we are all consenting adults here)

    self.m_objectList = [None] * OBJTYPE_LAST  # was CNtlLinkList[OBJTYPE_LAST]



# #endif
