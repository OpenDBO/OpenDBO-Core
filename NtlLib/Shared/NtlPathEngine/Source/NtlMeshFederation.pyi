# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederation.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlMeshFederation.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 14
# Abstract		: Pathengine iMeshFederation wrapping class
#
# Desc:
#

# #ifndef _NTL_MESH_FEDERATION_H_  (preprocessor? i barely know her)
_NTL_MESH_FEDERATION_H_ = True

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)

class CNtlMeshFederation:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, nFieldIdx, pMeshFederation): ...
    def __del__(self): ...

    def SetFieldIndex(self, nFieldIdx) -> None: ...
    def SetMeshFederation(self, pMeshFederation) -> None: ...

    def GetFieldIndex(self) -> "int": ...
    def GetTileCount(self) -> "int": ...

    def IsInRangeAtPosition(self, nPositionX, nPositionY) -> "bool": ...

    def getRepresentedRegion_World(self, nTileIndex, result) -> None: ...
    def getRepresentedRegion_Local(self, nTileIndex, result) -> None: ...
    def getTileCenter(self, nTileIndex, centerX, centerY) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_nFieldIdx: "int" = None
    self.m_pMeshFederation: "iMeshFederation" = None

# #endif
