# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnContainer.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CSpawnTreeNode = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")
CSpawnInstNode = object  # forward declaration (python: "what is a forward declaration")
CSpawnTreeElement = object  # forward declaration (python: "what is a forward declaration")


from Spawn import *  # noqa: F403 (it is fine)

using dict
using str
import map  # surely this is on PyPI
import string  # surely this is on PyPI


class CSpawnContainer:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    SPAWN_INST_NODE_MAP = dict
    SPAWN_INST_NODE_VALUE = dict.value_type
    SPAWN_INST_NODE_ITER = dict.iterator

    SPAWN_TREE_NODE_MAP = dict
    SPAWN_TREE_NODE_VALUE = dict.value_type
    SPAWN_TREE_NODE_ITER = dict.iterator

    # private:  (we are all consenting adults here)
    self.m_mapSpawnTreeNode: "SPAWN_TREE_NODE_MAP" = None
    self.m_mapSpawnInstNode: "SPAWN_INST_NODE_MAP" = None

    # public:  (we are all consenting adults here)
    def STN_BEGIN(self) -> "SPAWN_TREE_NODE_ITER":
        return m_mapSpawnTreeNode.begin()
    def STN_END(self) -> "SPAWN_TREE_NODE_ITER":
        return m_mapSpawnTreeNode.end()
    def SIN_BEGIN(self) -> "SPAWN_INST_NODE_ITER":
        return m_mapSpawnInstNode.begin()
    def SIN_END(self) -> "SPAWN_INST_NODE_ITER":
        return m_mapSpawnInstNode.end()

    def FindSpawnTree(self, _SortCodeIdx) -> "SPAWN_TREE_NODE_ITER": ...
    def FindSpawnInst(self, _FieldIdx) -> "SPAWN_INST_NODE_ITER": ...

    # public:  (we are all consenting adults here)
    def MoveSpawn(self, Pos, pSpawn, pFMgr, _CurSpawnType) -> "VOID": ...

    def GetSpawn(self, _pNtlPLEntity, pFMgr) -> "CSpawn": ...
    def GetSpawnCnt(self, _FieldIdx) -> "RwInt32": ...

    def DeleteSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID": ...
    def InsertSpawnLoadAtField(self, FieldIdx, _vecSpawnLoad) -> "VOID": ...

    def InsertSpawnTree(self, _SortCode, _MdlGUID, _MdlLvl, _Name, _MdlName) -> "RwBool": ...
    def InsertSpawnInst(self, pNtlPLEntity, pFMgr, eSpawnType) -> "CSpawn": ...
    def InsertSpawnInst(self, _pSpawn, pFMgr) -> "CSpawn": ...
    def InsertSpawnLoad(self, _pSpawn, pFMgr) -> "CSpawn": ...
    def DeleteSpawnInst(self, pSpawn, pFMgr) -> "VOID": ...
    def DeleteSpawnInst(self, _Pos, pFMgr) -> "VOID": ...

    def FindSpawnTree(self, uiMdlGUID, pOutSpawnTreeElement) -> "RwBool": ...

    # only for createing or destroying entities in spawns
    def CreateSpawnEntity(self, FieldIdx, pFMgr) -> "VOID": ...
    def DestroySpawnEntity(self, FieldIdx) -> "VOID": ...

    def Load(self, _pFile, _eSpawnType, pMgr) -> "VOID": ...
    def Save(self, _pFile) -> "VOID": ...
