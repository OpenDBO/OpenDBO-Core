# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathSeamlessManager.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathEngineHelper.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 16
# Abstract		: NTL Pathengine seamless loading/pathfinding module
#
# Desc:
#
# 현재 agent position을 기준으로 가장 가까운 위치의 Tile 들 부터 로드하여 list에 넣어 놓는다.
# 03. 16 기준 현재 작성중

# #ifndef _NTL_PATH_SEAMLESS_H_  (preprocessor? i barely know her)
_NTL_PATH_SEAMLESS_H_ = True

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
from NtlSeamlessMesh import *  # noqa: F403 (it is fine)
from NtlSimpleDOM import *  # noqa: F403 (it is fine)
from NtlPathSeamlessLoadingManager import *  # noqa: F403 (it is fine)

CNtlMeshFederation = object  # forward declaration (python: "what is a forward declaration")
CNtlMeshFederationContainer = object  # forward declaration (python: "what is a forward declaration")

class CNtlPathSeamlessManager:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def ClearMeshFederationContainer(self) -> None: ...
    def ClearSeamlessMesh(self) -> None: ...

    def AddAgentSize(self, nAgnetSize) -> None: ...
    def GetAgentList(self, listAgent) -> None: ...

    def Start(self, nWorldIndex) -> None: ...
    def Stop(self) -> None: ...

    # Change World
    def ChangeWorld(self, nWorldIndex) -> None: ...
    def IsLoadedWorld(self, nWorldIndex) -> "bool": ...
    def GetLoadedWorldSize(self) -> "int": ...

    # Mesh 관련
    def IsLoadedMesh(self, pMesh) -> "bool": ...
    def IsLoadedMesh(self, nWorldIndex, nFieldIndex, nTileIndex) -> "bool": ...

    def IsSeamlessRangeOver(self, pMesh) -> "bool": ...

    def UpdatePosition(self, nPositionX, nPositionY, nPositionZ=0) -> "bool": ...

    # Path 요청 함수
    def FindShortestPath(self, nAgentSize, nSrcPositionX, nSrcPositionY, nSrcPositionZ, nDestPositionX, nDestPositionY, nDestPositionZ, listPath) -> "iPath": ...

    # protected:  (we are all consenting adults here)
    def LoadSeamlessMesh(self, nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY) -> "CNtlSeamlessMesh": ...
    def CreateSeamlessMesh(self, nWorldIndex, nFieldIndex, nTileIndex, rangeAtWorld, rangeAtLocal, nCenterAtWorldX, nCenterAtWorldY) -> "CNtlSeamlessMesh": ...

    def CreateMeshFederationContainer(self, nWorldIndex) -> "CNtlMeshFederationContainer": ...
    def LoadWorldMeshFederation(self, nWorldIndex) -> "bool": ...
    def LoadWorldMeshFederationByInfoScript(self, nWorldIndex, worldinfoScript) -> "bool": ...

    def FindOverlappedMeshFederation(self, nPositionX, nPositionY, nPositionZ, listOverlapped) -> None: ...

    def FindOverlappedMeshFederationByRange(self, range, listOverlapped) -> None: ...

    def SortSeamlessMeshCompare(self, pLeft, pRight) -> "bool": ...

    # protected:  (we are all consenting adults here)
    mapdef_WorldMeshFederation = dict
    self.m_mapWorldPath: "mapdef_WorldMeshFederation" = None

    listdef_NtlSeamlessMesh = list < CNtlSeamlessMesh >
    self.m_listMesh: "listdef_NtlSeamlessMesh" = None

    self.m_nCurrentWorldIndex: "int" = None

    self.m_nSeamlessRange: "int" = None
    self.m_nCurrentPositionX: "int" = None
    self.m_nCurrentPositionY: "int" = None
    self.m_nCurrentPositionZ: "int" = None

    # 구동되고 있는 PathManager의 AgentSize들
    vecdef_AgentSize = list
    self.m_vecAgentSize: "vecdef_AgentSize" = None

    # 현재 Seamless가 구동되고 있는가?
    self.m_bIsStart: "bool" = None

# #endif
