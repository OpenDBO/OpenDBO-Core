# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LocalisedConvexShapeSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/LocalisedConvexShapeSet.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef LOCALISED_CONVEX_SHAPE_SET_INCLUDED  (preprocessor? i barely know her)
LOCALISED_CONVEX_SHAPE_SET_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)

cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")

class cLocalisedConvexShape_ShapesInFaceIterator:
    # public:  (we are all consenting adults here)

    self._faceIndex: "tSigned32" = None
    self._indexInFace: "tSigned32" = None

class cLocalisedConvexShapeSet(iLineCollisionTester, iPointCollisionTester):
    self._facesInMesh: "tSigned32" = None
    list _expansions
    #    std::vector<std::vector<size_t> > _expansionLookup;
    self._expansionLookup: "cCollapsedVectorVector<tSigned32>" = None
    self._setCompletedCalled: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, facesInMesh): ...

    # generation, regeneration and modifications

    def clear(self) -> None: ...
    def deleteAllAndClear(self) -> None: ...

    # ownership of the shape is not taken here
    def push_back(self, shape) -> None: ...

    def setCompleted(self) -> None: ...

    def shrinkToFit(self) -> None: ...

    # end user

    def size(self) -> "tSigned32":
        return SizeL(_expansions)
    def empty(self) -> "bool":
        return _expansions.empty()
    def __operator__5b_5d__(self, index) -> "cLocalisedConvexShape":
        return *_expansions[index]
    def shapesInFace(self, faceIndex) -> "tSigned32":
        return _expansionLookup.subVectorSize(faceIndex)
    def indexForShapeInFace(self, faceIndex, indexInFace) -> "tSigned32":
        return _expansionLookup[faceIndex][indexInFace]
    def shapeInFace(self, faceIndex, indexInFace) -> "cLocalisedConvexShape":
        return *_expansions[indexForShapeInFace(faceIndex, indexInFace)]

    tShapesInFaceIterator = cLocalisedConvexShape_ShapesInFaceIterator
    def initShapesInFaceIterator(self, faceIndex, it) -> None: ...
    def nextShapeInFace(self, it, index, shapePtr) -> "bool": ...
    def nextShapeInFace(self, it, shapePtr) -> "bool": ...

    # interface for iPointCollisionTester

    def testPointCollision(self, qc, f, p) -> "bool": ...
    def testPointCollision(self, qc, f, p) -> "bool": ...

    # interface for iLineCollisionTester

    def testCollision(self, qc, from, to) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool": ...
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool": ...

# #endif
