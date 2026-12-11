# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorPVS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorPVS.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

dPVS_LINE_TEST_EXTENT = (RwReal(dGET_WORLD_PARAM().WorldSectorTileSize) * 2.0)
dPVS_SECTOR_EXTENT_CNT = (6)
dPVS_TOT_CELL_CNT = ((dPVS_SECTOR_EXTENT_CNT + dPVS_SECTOR_EXTENT_CNT + 1) * (dPVS_SECTOR_EXTENT_CNT + dPVS_SECTOR_EXTENT_CNT + 1))
dPVS_LAYER_CNT = (6)

CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldSectorPVS:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    # sector PVS visibility
    self.m_Visibility: "RwBool" = None

    # RB -> LT order
    self.m_pVisibilityNeighbor: "BYTE" = None

    # private:  (we are all consenting adults here)
    def TestPVS(self, _SrcSecIdx, _DstSecIdx, _CurArrayIdx, fEpsilsonHeight=10.0/*CharHeight*/) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.m_pPVSAreaFilter: "RwImage" = None
    self.m_LockedPVSSector: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def SetPVSAreaFilter(self, _pPVSAreaFilter) -> "VOID": ...
    def GetPVSAreaTotNum(self) -> "RwInt32": ...
    def GetPVSAreaSectorArray(self, _vecPVSAreaSectorArray) -> "RwBool": ...
    def RenderLockingGuideLine(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def GetVisibility(self) -> "RwBool":
        return m_Visibility
    def SetVisibility(self, _SectorIdx, _Visible) -> "VOID": ...
    def GetEnable(self) -> "RwBool":
        return (m_pVisibilityNeighbor ? True : False)
    def SetVisibilityNeighbor(self, _VisibilityNeighbor) -> "VOID": ...
    def GetVisibilityNeighbor(self, _NeighborIdx, _iLayer=0) -> "RwInt32": ...
    def GetPVSAppliedNeighborSectorNum(self, _CurSectorIdx, _iLayer=0) -> "RwInt32": ...
    def GetVisibilityNeighbor(self) -> "BYTE":
        return m_pVisibilityNeighbor

    def CreatePVS(self, _SectorIdx, fEpsilsonHeight=10.0/*CharHeight*/) -> "VOID": ...
    def DestroyPVS(self, _SectorIdx) -> "VOID": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

dPVS_LINE_TEST_EXTENT = (RwReal(dGET_WORLD_PARAM().WorldSectorTileSize) * 2.0)
dPVS_SECTOR_EXTENT_CNT = (6)
dPVS_TOT_CELL_CNT = ((dPVS_SECTOR_EXTENT_CNT + dPVS_SECTOR_EXTENT_CNT + 1) * (dPVS_SECTOR_EXTENT_CNT + dPVS_SECTOR_EXTENT_CNT + 1))
dPVS_LAYER_CNT = (6)

CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")


class CNtlWorldSectorPVS(CNtlWorldFileMemAccessor):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    # sector PVS visibility
    self.m_Visibility: "RwBool" = None

    # RB -> LT order
    self.m_pVisibilityNeighbor: "BYTE" = None

    # private:  (we are all consenting adults here)
    def TestPVS(self, _SrcSecIdx, _DstSecIdx, _CurArrayIdx, fEpsilsonHeight=10.0/*CharHeight*/) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.m_pPVSAreaFilter: "RwImage" = None
    self.m_LockedPVSSector: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def SetPVSAreaFilter(self, _pPVSAreaFilter) -> "VOID": ...
    def GetPVSAreaTotNum(self) -> "RwInt32": ...
    def GetPVSAreaSectorArray(self, _vecPVSAreaSectorArray) -> "RwBool": ...
    def RenderLockingGuideLine(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def GetVisibility(self) -> "RwBool":
        return m_Visibility
    def SetVisibility(self, _SectorIdx, _Visible) -> "VOID": ...
    def GetEnable(self) -> "RwBool":
        return (m_pVisibilityNeighbor ? True : False)
    def SetVisibilityNeighbor(self, _VisibilityNeighbor) -> "VOID": ...
    def GetVisibilityNeighbor(self, _NeighborIdx, _iLayer=0) -> "RwInt32": ...
    def GetPVSAppliedNeighborSectorNum(self, _CurSectorIdx, _iLayer=0) -> "RwInt32": ...
    def GetVisibilityNeighbor(self) -> "BYTE":
        return m_pVisibilityNeighbor

    def CreatePVS(self, _SectorIdx, fEpsilsonHeight=10.0/*CharHeight*/) -> "VOID": ...
    def DestroyPVS(self, _SectorIdx) -> "VOID": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
