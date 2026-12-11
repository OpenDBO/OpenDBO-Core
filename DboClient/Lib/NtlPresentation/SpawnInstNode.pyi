# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnInstNode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnInstNode.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Spawn import *  # noqa: F403 (it is fine)

using list
import vector  # surely this is on PyPI


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")


class CSpawnInstNode:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    vector<CSpawn*> m_vecSpawn

    # public:  (we are all consenting adults here)
    def BEGIN(self) -> "vector<CSpawn*>.iterator":
        return m_vecSpawn.begin()
    def END(self) -> "vector<CSpawn*>.iterator":
        return m_vecSpawn.end()

    # public:  (we are all consenting adults here)
    def Insert(self, _pNtlPLEntity, _eSpawnType) -> "CSpawn": ...
    def Insert(self, _pSpawn) -> "CSpawn": ...
    def Delete(self, _pNtlPLEntity) -> "VOID": ...
    def Delete(self, _pSpawn) -> "VOID": ...
    def Delete(self, _Pos) -> "VOID": ...
    def DeleteSpawnElement(self, _pSpawn) -> "VOID": ...

    def CreateEntity(self, pMgr) -> "VOID": ...
    def DestroyEntity(self) -> "VOID": ...

    def GetSpawnNestCnt(self) -> "RwInt32": ...
    def GetSpawnCnt(self) -> "RwInt32":
        return RwInt32(m_vecSpawn.size())
    def GetSpawn(self, _pNtlPLEntity) -> "CSpawn": ...
    def InsertSpawnLoadAtField(self, _vecSpawnLoad) -> "VOID": ...
    def DeleteSpawnLoadAtField(self, _vecSpawnLoad) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def Save(self, _pFile) -> "VOID": ...
