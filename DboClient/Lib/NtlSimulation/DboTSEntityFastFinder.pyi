# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSEntityFastFinder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSEntityFastFinder.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSENTITYFASTFINDER_H_  (preprocessor? i barely know her)
_DBO_TSENTITYFASTFINDER_H_ = True


from NtlSharedType import *  # noqa: F403 (it is fine)


sWORLD_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


class eTS_ENTITY_TYPE(IntEnum):
    eTS_ENTITY_TYPE_NPC = auto()


@dataclass  # was a struct
class sTSEntity:
    def __init__(self, eTSEntityType, fX, fZ, uiTSEntityID):
        super().__init__()  # was a C++ initializer list: eTSEntityType( eTSEntityType ), fX( fX ), fZ( fZ ), uiTSEntityID( uiTSEntityID )

    self.eTSEntityType: "eTS_ENTITY_TYPE" = None
    RwReal fX, fZ
    self.uiTSEntityID: "RwUInt32" = None


class CDboTSWorldMng:
    # public:  (we are all consenting adults here)
    listdef_EntityList = list
    SectorInfo = listdef_EntityList
    PSectorInfo = listdef_EntityList

    listdef_SectorGarbageList = list

    # protected:  (we are all consenting adults here)
    RwReal m_fWorldMinX, m_fWorldMaxX
    RwReal m_fWorldMinZ, m_fWorldMaxZ
    self.m_fSectorSize: "RwReal" = None

    self.m_nWorldSectorWidthCnt: "RwInt32" = None

    self.m_defGarvageList: "listdef_SectorGarbageList" = None
    self.m_pSectorInfo: "PSectorInfo" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, fWorldMinX, fWorldMaxX, fWorldMinZ, fWorldMaxZ, fSectorSize) -> "RwBool": ...
    def Delete(self) -> None: ...

    def AddNPC(self, fX, fZ, uiTSEntityID) -> "RwBool": ...

    def IsEmptyEntity(self) -> "RwBool": ...
    def FindEntity(self, fX, fZ, fRadius, FindEntityList) -> None: ...

    # protected:  (we are all consenting adults here)
    def ConvertPosToIndex(self, fX, fZ, nX, nZ) -> "RwBool": ...
    def ConvertPosToIndexX(self, fX, nX) -> None: ...
    def ConvertPosToIndexZ(self, fZ, nZ) -> None: ...


class CDboTSEntityFastFinder:
    # Declarations
    # public:  (we are all consenting adults here)
    SECTOR_SIZE = (768.)

    mapdef_WorldList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defWorldList: "mapdef_WorldList" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Create(self) -> "RwBool": ...
    def Delete(self) -> None: ...

    def CreateWorldMng(self, pWorldTblIdx) -> "CDboTSWorldMng": ...
    def DeleteWorldMng(self, pWorldMng) -> None: ...
    def FindWorldMng(self, WorldTblIdx) -> "CDboTSWorldMng": ...


# #endif
