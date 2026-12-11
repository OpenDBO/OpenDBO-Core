# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/QueryContext.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/QueryContext.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef QUERY_CONTEXT_INCLUDED  (preprocessor? i barely know her)
QUERY_CONTEXT_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
cFlagVector = object  # forward declaration (python: "what is a forward declaration")
cAStarHeapPool = object  # forward declaration (python: "what is a forward declaration")
cBitVector = object  # forward declaration (python: "what is a forward declaration")

class cQueryContext:
    tSigned32 _currentQuery, _nextQuery

    self._mesh: "tMesh" = None
    self._meshHasInternalVertices: "bool" = None
    self._numberOfInternalFaces: "tSigned32" = None
    self._maxElementCountRequirement: "tSigned32" = None

    self._flagVector: "cFlagVector" = None
    self._flagVectorLocked: "bool" = None

    self._generalPurposeBuffer: "char" = None
    self._generalPurposeBufferSize: "tSigned32" = None
    self._generalPurposeBufferLocked: "bool" = None

    self._elementBitBuffer: "cBitVector" = None
    self._elementBitBufferLocked: "bool" = None

    # public:  (we are all consenting adults here)

    self._heapPool: "cAStarHeapPool" = None

    def __init__(self, mesh, numberOfInternalFaces, meshHasInternalVertices, heapPool): ...
    def __del__(self): ...

    def enter(self) -> None: ...
    def exit(self) -> None: ...

    def insideQuery(self) -> "bool":
        return _currentQuery >= 0

    #.. add when required
    #    void addFlagsSizeRequirement(tSigned32 maxSize);
    #    void addGeneralPurposeSizeRequirement(tSigned32 maxSize);

    def addElementCountRequirement(self, elementCount) -> None: ...

    # interface provided for use by code inside a query

    #... support const meshes
    def refMesh(self) -> "tMesh":
        assertD(insideQuery())
        return tMesh&(_mesh)
    def getNumberOfInternalFaces(self) -> "tSigned32":
        return _numberOfInternalFaces
    def meshHasInternalVertices(self) -> "bool":
        return _meshHasInternalVertices

    def getMaxElementCount(self) -> "tSigned32":
        return _maxElementCountRequirement

    def lockFlagVector(self, sizeRequired) -> "cFlagVector": ...
    def lockFaceFlagVector(self) -> "cFlagVector": ...
    def lockElementFlagVector(self) -> "cFlagVector": ...
    def releaseFlagVector(self) -> None: ...

    def lockGeneralPurposeBuffer(self, sizeRequired) -> "char": ...
    def lockFaceBuffer(self) -> "tFace": ...
    def releaseGeneralPurposeBuffer(self) -> None: ...

    def lockElementBitBuffer(self) -> "cBitVector": ...
    def releaseElementBitBuffer(self) -> None: ...

# #endif
