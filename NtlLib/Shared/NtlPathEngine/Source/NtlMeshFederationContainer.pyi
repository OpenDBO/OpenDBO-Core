# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationContainer.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlMeshFederationContainer.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 12
# Abstract		: Ntl MeshFederation Container
#
# Desc:
#

# #ifndef _NTL_MESH_FEDERATION_CONTAINER_H_  (preprocessor? i barely know her)
_NTL_MESH_FEDERATION_CONTAINER_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import string  # surely this is on PyPI
import list  # surely this is on PyPI
from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)

from NtlPathEngineDef import *  # noqa: F403 (it is fine)

CNtlMeshFederation = object  # forward declaration (python: "what is a forward declaration")

class CNtlMeshFederationContainer:
    # public:  (we are all consenting adults here)
    def __init__(self, nIdx): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    # return world index
    def GetWorldIndex(self) -> "int": ...

    # add to federation header info
    def AddFederation(self, nFieldIdx) -> None: ...
    def AddFederation(self, fname) -> None: ...

    # get federation header at nFieldIdx
    def GetFederation(self, nFieldIdx) -> "CNtlMeshFederation": ...
    def GetFederation(self, fname) -> "CNtlMeshFederation": ...

    # get overapped federation's list
    def GetOverlappedFederation(self, nPositionX, nPositionY, outList) -> None: ...
    def FindOverlappedMeshFederation(self, nPositionX, nPositionY, listOverlapped) -> None: ...
    def FindOverlappedMeshFederationByRange(self, range, listOverlapped) -> None: ...

    # protected:  (we are all consenting adults here)
    mapdef_Federation = dict
    self.m_mapFederation: "mapdef_Federation" = None

    self.m_nWorldIdx: "int" = None

# #endif
