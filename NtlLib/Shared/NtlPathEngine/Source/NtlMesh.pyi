# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMesh.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlMesh.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 14
# Abstract		: Pathengine iMesh Wrapping class
#
# Desc:
#

# #ifndef _NTL_MESH_H_  (preprocessor? i barely know her)
_NTL_MESH_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

class CNtlMesh:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, nWorldIndex, nFieldIndex, nTileIndex, rangeWorld, rangeLocal, nCenterAtWorldX, nCenterAtWorldY, pMesh=None, pContext=None): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def SetWorldIndex(self, nWorldIndex) -> None: ...
    def SetFieldIndex(self, nFieldIndex) -> None: ...
    def SetTileIndex(self, nTileIndex) -> None: ...
    def SetMesh(self, pMesh) -> None: ...
    def SetCollisionContext(self, pCollisionContext) -> None: ...
    def SetRangeAtWorld(self, range) -> None: ...

    def AddAgent(self, nRadiusSize) -> None: ...

    def GetWorldIndex(self) -> "int": ...
    def GetFieldIndex(self) -> "int": ...
    def GetTileIndex(self) -> "int": ...
    def GetMesh(self) -> "iMesh": ...
    def GetCollisionContext(self) -> "iCollisionContext": ...
    def GetRangeAtWorld(self) -> "cHorizontalRange": ...
    def GetTileCenterAtWorldX(self) -> "int": ...
    def GetTileCenterAtWorldY(self) -> "int": ...

    def IsRangeOverlapped(self, range) -> "bool": ...

    # Wrapping
    def PlaceAgent(self, shape, position) -> "iAgent": ...
    def FindClosestUnobstructedPosition(self, shape, context, position, maximumDistance) -> "cPosition": ...
    def FindShortestPath(self, nShapeRadius, start, goal) -> "iPath": ...


    # PreProcess
    # public:  (we are all consenting adults here)
    def LoadMesh(self, fileName) -> "bool": ...

    def BuildPreProcessFor(self, filename, nAgentSize) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_nWorldIdx: "int" = None
    self.m_nFieldIdx: "int" = None
    self.m_nTileIdx: "int" = None
    self.m_pMesh: "iMesh" = None
    self.m_pCollisionContext: "iCollisionContext" = None

    self.m_rangeRepresentWorld: "cHorizontalRange" = None
    self.m_rangeRepresentLocal: "cHorizontalRange" = None

    self.m_nCenterAtWorldX: "int" = None
    self.m_nCenterAtWorldY: "int" = None

    mapdef_Shape = dict
    self.m_mapAgentShape: "mapdef_Shape" = None

# #endif
