# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/Spawn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/Spawn.h` (182 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from SpawnMacro import *  # noqa: F403 (it is fine)

using list
using str
import vector  # surely this is on PyPI
import string  # surely this is on PyPI


CSpawnParty = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")


class eSPAWN_TYPE(IntEnum):
    eSPAWN_NPC = 0
    eSPAWN_MOB = auto()

class eSPAWN_ARROW_TYPE(IntEnum):
    eSAT_NEST_DEFAULT = 0
    eSAT_NEST_SELECT = auto()
    eSAT_NEST_DELETE = auto()


class CSpawn:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    # Nest prop.
    self.m_NestRange: "RwInt32" = None
    self.m_NestSpawnCnt: "RwInt32" = None
    self.m_NestPathIndex: "RwInt32" = None

    # Group Index
    self.m_GroupIdx: "DWORD" = None

    self.m_PlayScriptIdx: "DWORD" = None
    self.m_PlayScriptSceneIdx: "DWORD" = None

    self.m_AIScriptIdx: "DWORD" = None
    self.m_AIScriptSceneIdx: "DWORD" = None

    # public:  (we are all consenting adults here)
    # Main spawn obj.
    self.m_pNtlPLEntity: "CNtlPLEntity" = None

    # Spawn nest members
    vector<CNtlPLEntity*> m_vecNtlPLEntity

    # protected:  (we are all consenting adults here)
    # Arrow UI
    self.m_pNestArrowEntity: "CNtlPLEntity" = None
    self.m_pSelectedArrowEntity: "CNtlPLEntity" = None
    self.m_pPlayerNameEntity: "CNtlPLEntity" = None

    self.m_FollowDist: "RwV3d" = None
    self.m_pSpawnParty: "CSpawnParty" = None
    self.m_SpawnMacro: "CSpawnMacro" = None

    self.m_VisibleFlag: "RwBool" = None

    # public:  (we are all consenting adults here)
    # model name
    self.m_MdlName: "string" = None

    # display name
    self.m_Name: "string" = None

    self.m_S: "RwReal" = None
    self.m_R: "RwV3d" = None
    self.m_T: "RwV3d" = None

    self.m_MdlGUID: "DWORD" = None

    # public:  (we are all consenting adults here)
    def Update(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def Move(self, Pos, pMgr) -> "VOID": ...
    def Rotate(self, RotDelta) -> "VOID": ...
    def Compare(self, _pNtlPLEntity) -> "RwBool": ...

    def SetFollowDist(self, _FollowDist) -> "VOID":
        m_FollowDist = _FollowDist
    def SetSpawnMacro(self, _SpawnMacro) -> "VOID":
        m_SpawnMacro = _SpawnMacro
    def SetSpawnName(self, _Name) -> "VOID": ...
    def SetNtlPLEntity(self, _NtlPLEntity) -> "VOID": ...
    def SetNestArrow(self, _eSpawnArrowType) -> "VOID": ...
    def SetNestMembers(self, _Cnt, pMgr) -> "VOID": ...
    def SetPartyColor(self, RGBA) -> "VOID": ...
    def SetPartyLeader(self, IsLeader) -> "VOID": ...
    def SetPartyFollow(self, IsFollow) -> "VOID": ...
    def SetVisible(self, IsVisble) -> "VOID": ...
    def SetPathIndex(self, _PathIndex) -> "VOID":
        m_NestPathIndex = _PathIndex
    def SetGroupIdx(self, _Idx) -> "VOID":
        m_GroupIdx = _Idx
    def SetPlayScriptIdx(self, _Idx) -> "VOID":
        m_PlayScriptIdx = _Idx
    def SetPlayScriptSceneIdx(self, _Idx) -> "VOID":
        m_PlayScriptSceneIdx = _Idx
    def SetAIScriptIdx(self, _Idx) -> "VOID":
        m_AIScriptIdx = _Idx
    def SetAIScriptSceneIdx(self, _Idx) -> "VOID":
        m_AIScriptSceneIdx = _Idx

    def GetFollowDist(self) -> "RwV3d":
        return m_FollowDist
    def GetNestMemberCnt(self) -> "RwInt32":
        return m_NestSpawnCnt
    def GetNestRange(self) -> "RwInt32":
        return m_NestRange
    def GetSpawnMacro(self) -> "CSpawnMacro":
        return m_SpawnMacro
    def GetNtlPLEntity(self) -> "CNtlPLEntity":
        return m_pNtlPLEntity
    def GetSpawnParty(self) -> "CSpawnParty":
        return m_pSpawnParty
    def GetPathIndex(self) -> "RwInt32":
        return m_NestPathIndex
    def GetGroupIdx(self) -> "DWORD":
        return m_GroupIdx
    def GetPlayScriptIdx(self) -> "DWORD":
        return m_PlayScriptIdx
    def GetPlayScriptSceneIdx(self) -> "DWORD":
        return m_PlayScriptSceneIdx
    def GetAIScriptIdx(self) -> "DWORD":
        return m_AIScriptIdx
    def GetAIScriptSceneIdx(self) -> "DWORD":
        return m_AIScriptSceneIdx

    def CreateEntity(self, pMgr) -> "VOID": ...
    def DestroyEntity(self) -> "VOID": ...
    def CreateParty(self, pSpawnParty) -> "VOID": ...
    def DestroyParty(self) -> "VOID": ...
    def RefreshNestMembers(self, pMgr) -> "VOID": ...
    def RefreshNameBox(self) -> "VOID": ...
    def Save(self, _pFile) -> "VOID": ...
    def Load(self, _pFile) -> "VOID": ...
    def RenderText(self) -> "VOID": ...


    @abstractmethod
    def GetSpawnType(self) -> "eSPAWN_TYPE": ...


    # VOID* GetSpawnTblDat() = 0

# 내부에서 싱글턴 사용으로 사용에 난해할 수 있어 일단은 따로 만든다.
# 나중에 시간에 될 때 전부 합치는 방안을 모색해 보자.
class CMergeSpawn:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFile) -> "RwBool": ...
    def Save(self, pFile) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.dwMdlGUID: "DWORD" = None
    self.iNestRange: "RwInt32" = None
    self.iNestSpawnCnt: "RwInt32" = None
    self.iNestPathIndex: "RwInt32" = None

    self.iPartyIndex: "RwInt32" = None
    self.bPartyLeader: "RwBool" = None

    self.vFollowDist: "RwV3d" = None

    self.SpawnMacro: "CSpawnMacro" = None

    self.iLenModelName: "RwInt32" = None
    self.strModelName: "str" = None

    self.iLenDisplayName: "RwInt32" = None
    self.strDisplayName: "str" = None

    self.fS: "RwReal" = None
    self.vR: "RwV3d" = None
    self.vT: "RwV3d" = None

    self.dwGroupIdx: "DWORD" = None
    self.dwPlayScriptIdx: "DWORD" = None
    self.dwPlayScriptSceneIdx: "DWORD" = None

    self.dwAIScriptIdx: "DWORD" = None
    self.dwAIScriptSceneIdx: "DWORD" = None

    self.uiMergeTemp: "RwUInt32" = None
