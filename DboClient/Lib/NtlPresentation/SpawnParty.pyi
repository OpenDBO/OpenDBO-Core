# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SpawnParty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SpawnParty.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


using list
using dict
import vector  # surely this is on PyPI
import map  # surely this is on PyPI


CSpawn = object  # forward declaration (python: "what is a forward declaration")
CSpawnParty = object  # forward declaration (python: "what is a forward declaration")
CSpawnPartyPath = object  # forward declaration (python: "what is a forward declaration")

CMergeSpawn = object  # forward declaration (python: "what is a forward declaration")

class CSpawnPartyContainer:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __del__(self):
        pass

    SPAWN_PARTY_MAP = dict
    SPAWN_PARTY_VALUE = dict.value_type
    SPAWN_PARTY_ITER = dict.iterator

    # private:  (we are all consenting adults here)
    self.m_PartyIdx: "DWORD" = None
    self.m_PartyColorIdx: "RwInt32" = None
    self.m_PartyColor = [None] * 7  # was RwRGBA[7]

    # public:  (we are all consenting adults here)
    self.m_mapSpawnParty: "SPAWN_PARTY_MAP" = None

    # public:  (we are all consenting adults here)
    def GetNextPartyIdx(self) -> "DWORD":
        return m_PartyIdx += 1
    def GetNextPartyColor(self) -> "RwRGBA": ...
    def GetSpawnParty(self, Index) -> "CSpawnParty": ...

    # public:  (we are all consenting adults here)
    def Save(self, _pFile) -> "VOID": ...
    def Load(self, _pFile) -> "VOID": ...
    def Create(self) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

class CSpawnParty:
    # public:  (we are all consenting adults here)
    def __init__(self, _PartyIdx): ...
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_RGBA: "RwRGBA" = None
    self.m_pLeaderSpawn: "CSpawn" = None
    self.m_IsFollow: "RwBool" = None
    vector<CSpawn*> m_vecSpawn
    self.m_pPath: "CSpawnPartyPath" = None
    self.m_CurPartyIdx: "DWORD" = None

    # public:  (we are all consenting adults here)
    def InsertSpawn(self, _pSpawn) -> "VOID": ...
    def DeleteSpawn(self, _pSpawn) -> "RwInt32": ...
    def GetPartyMemberCnt(self) -> "RwInt32":
        return m_vecSpawn.size()
    def GetLeader(self) -> "CSpawn":
        return m_pLeaderSpawn
    def GetFollow(self) -> "RwBool":
        return m_IsFollow
    def SetLeader(self, _pSpawn, _IsLeader) -> "VOID": ...
    def SetFollow(self, _IsFollow) -> "VOID": ...
    def SetColor(self, RGBA) -> "VOID":
        m_RGBA = RGBA
    def GetColor(self) -> "RwRGBA":
        return m_RGBA
    def GetPartyIdx(self) -> "RwInt32": ...
    def RefreshFollowDist4AllMembers(self) -> "RwBool": ...
    def Save(self, _pFile) -> "VOID": ...

# CSpawnParty를 상속 받으려 했으나 생성자에서 Singleton을 사용하기 때문에 일단은 따로 만든다.
# 나중에 시간이 있을 때 합치는 방법을 검토해 본다.
class CMergeSpawnParty:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFile) -> "RwBool": ...
    def Save(self, pFile) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.rgba: "RwRGBA" = None
    self.bIsFollow: "RwBool" = None
    self.dwPartyIdx: "DWORD" = None
    self.dwCurPartyIdx: "DWORD" = None


    list vecSpawn
