# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorManager.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)
from FileController import *  # noqa: F403 (it is fine)
from FileMem import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
CFileMem = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldSectorManager(CFileController, CFileMem):
    # friend class CNtlWorldFieldManager  (python has no friends)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Free(self) -> None: ...

    # private:  (we are all consenting adults here)
    # verification
    def IsSectorValid(self, Idx) -> "RwBool": ...
    def IsSectorValid(self, Pos) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def CreateInMemory(self, SectorIdx) -> "RwBool": ...
    def DeleteInMemory(self, SectorIdx, SaveSwapInToolMode=True) -> "RwBool": ...
    def CreateFromFile(self, FieldTexInfo, SectorIdx, pFile) -> "RwBool": ...
    def DeleteIntoFile(self, SectorIdx, pFile) -> "RwBool": ...

    def UpdateTexLyr(self, CurFieldTexInfo, SectorIdx, IdxLyr, IdxMenu) -> "RwBool": ...
    def UpdateTexMat(self, CurFieldTexInfo, SectorIdx, IdxLyr) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def SetWorldSector(self, pWorldSector) -> None: ...
    def GetSectorIdx(self, Pos) -> "RwInt32": ...
    def GetNeighborSectors(self, _IdxCurSector, _vecNeighborSectorIndices) -> "RwBool": ...
    def IsSectorLoaded(self, SectorIdx) -> "RwBool": ...
    def UpdateSectorMap(self, Pos) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.m_pSectors: "CNtlWorldSector" = None

    # current sector index
    self.m_IdxCurSector: "RwInt32" = None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
CFileMem = object  # forward declaration (python: "what is a forward declaration")


class CNtlWorldSectorManager(CFileController, CFileMem, CNtlWorldFileMemAccessor):
    # friend class CNtlWorldFieldManager  (python has no friends)

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Free(self) -> None: ...

    # private:  (we are all consenting adults here)
    # verification
    def IsSectorValid(self, Idx) -> "RwBool": ...
    def IsSectorValid(self, Pos) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def CreateInMemory(self, SectorIdx) -> "RwBool": ...
    def DeleteInMemory(self, SectorIdx, SaveSwapInToolMode=True) -> "RwBool": ...
    def CreateFromFile(self, FieldTexInfo, SectorIdx, pFile) -> "RwBool": ...
    def DeleteIntoFile(self, SectorIdx, pFile) -> "RwBool": ...

    def UpdateTexLyr(self, CurFieldTexInfo, SectorIdx, IdxLyr, IdxMenu) -> "RwBool": ...
    def UpdateTexMat(self, CurFieldTexInfo, SectorIdx, IdxLyr) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def SetWorldSector(self, pWorldSector) -> None: ...
    def GetSectorIdx(self, Pos) -> "RwInt32": ...
    def GetNeighborSectors(self, _IdxCurSector, _vecNeighborSectorIndices) -> "RwBool": ...
    def IsSectorLoaded(self, SectorIdx) -> "RwBool": ...
    def UpdateSectorMap(self, Pos) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.m_pSectors: "CNtlWorldSector" = None

    # current sector index
    self.m_IdxCurSector: "RwInt32" = None

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
