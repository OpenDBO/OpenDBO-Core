# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSpawnMergeManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSpawnMergeManager.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ntlworldcommon import *  # noqa: F403 (it is fine)
from spawn import *  # noqa: F403 (it is fine)
from spawnparty import *  # noqa: F403 (it is fine)
from pathlist import *  # noqa: F403 (it is fine)

dSPAWN_MERGE_TEMP_FLAG_SPAWN_POST_DELETE = 0x00000001
dSPAWN_MERGE_TEMP_FLAG_SPAWN_POST_INSERT = 0x00000002

class CNtlSpawnMergeContainer:
    # public:  (we are all consenting adults here)
    SPAWN_PARTY_MAP = dict
    SPAWN_PARTY_VALUE = dict.value_type
    SPAWN_PARTY_ITER = dict.iterator

    SPAWN_VEC = list
    SPAWN_VEC_ITER = list.iterator

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFilename) -> "RwBool": ...
    def Save(self, pFilename) -> "RwBool": ...
    def Free(self) -> None: ...

    def GetSpawnType(self) -> "RwInt32":
        return m_eSpawnType

    def MergePathUnlinkedSpawn(self, pBBoxDst, pBBoxSrc, pContainerSrc, pLogFile) -> "RwBool": ...
    def MergePathLinkedSpawn(self, pvecDeletePathIdxList, pvecInsertPathIdxList, pContainerSrc, pLogFile) -> "RwBool": ...

    def GetPathIdxListFromPathLinkedSpawnParty(self, pvPathMergeList, pLogFile) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def Load(self, pFile) -> "RwBool": ...
    def Save(self, pFile) -> "RwBool": ...

    def LoadSpawnType(self, pFile) -> "RwBool": ...
    def LoadSpawnParty(self, pFile) -> "RwBool": ...
    def LoadSpawnObject(self, pFile) -> "RwBool": ...

    def SaveSpawnType(self, pFile) -> "RwBool": ...
    def SaveSpawnParty(self, pFile) -> "RwBool": ...
    def SaveSpawnObject(self, pFile) -> "RwBool": ...

    def GetSpawnParty(self, dwIdx) -> "CMergeSpawnParty": ...

    def InsertSpawnParty(self, pSpawnParty) -> "RwBool": ...
    def RemoveSpawnParty(self, pSpawnParty) -> "RwBool": ...

    def InsertSpawn(self, pSpawn) -> "RwBool": ...
    def RemoveSpawn(self, pSpawn) -> "RwBool": ...

    def IndexingSpawnParty(self, dwStartIdx=0) -> "DWORD": ...

    # protected:  (we are all consenting adults here)
    self.m_eSpawnType: "RwInt32" = None

    self.m_dwPartyIdx: "DWORD" = None
    self.m_iPartyColorIdx: "RwInt32" = None

    self.m_vecSpawn: "SPAWN_VEC" = None
    self.m_mapSpawnParty: "SPAWN_PARTY_MAP" = None

class CNtlPathListMergeContainer:
    # public:  (we are all consenting adults here)
    PATH_LIST_MAP = dict
    PATH_LIST_VALUE = dict.value_type
    PATH_LIST_ITER = dict.iterator

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFilename) -> "RwBool": ...
    def Save(self, pFilename) -> "RwBool": ...
    def Free(self) -> None: ...

    def MergePathList(self, pvecDeletePathIdxList, pvecInsertPathIdxList, pContainerSrc) -> "RwBool": ...


    def GetPathListMap(self) -> "PATH_LIST_MAP":
        return &m_mapPathList

    # protected:  (we are all consenting adults here)
    def Load(self, pFile) -> "RwBool": ...
    def Save(self, pFile) -> "RwBool": ...

    def GetPathList(self, iIdx) -> "CMergePathList": ...

    def Insert(self, pPathList) -> "RwBool": ...
    def Remove(self, pPathList) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_mapPathList: "PATH_LIST_MAP" = None
