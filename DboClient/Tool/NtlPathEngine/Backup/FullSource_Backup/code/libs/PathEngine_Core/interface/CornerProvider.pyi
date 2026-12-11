# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CornerProvider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CornerProvider.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CORNER_PROVIDER_INCLUDED  (preprocessor? i barely know her)
CORNER_PROVIDER_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")

class cCornerProvider:
    self._mesh: "tMesh" = None
    self._pointAndAxisData: "list" = None
    self._faces: "list" = None

    # public:  (we are all consenting adults here)

    def __init__(self, mesh): ...

    def push_back(self, f, p, axisBefore, axisAfter) -> None:
        _faces.push_back(f.index())
        _pointAndAxisData.push_back(p)
        _pointAndAxisData.push_back(axisBefore)
        _pointAndAxisData.push_back(axisAfter)

    def clearWithoutFreeingBuffers(self) -> None: ...
    def completelyClear(self) -> None: ...

    def shrinkToFit(self) -> None: ...

    def add(self, rhs) -> None: ...
    def addFiltered(self, rhs, boundsMin, boundsMax) -> None: ...

    def sort(self) -> None: ...

    def save(self, numberToSave, os) -> None: ...
    def load(self, is) -> None: ...

    # used internally for the sort predicate

    def __operator___(self, lhsIndex, rhsIndex) -> "bool": ...

    # interface to support the state space

    def size(self) -> "tSigned32":
        return SizeL(_faces)
    def cornerFace(self, index) -> "tFace":
        return _mesh.faceAt(_faces[index])
    def cornerPoint(self, index) -> "tPoint":
        return _pointAndAxisData[index * 3]
    def axisBefore(self, index) -> "tPoint":
        return _pointAndAxisData[index * 3 + 1]
    def axisAfter(self, index) -> "tPoint":
        return _pointAndAxisData[index * 3 + 2]

# #endif
