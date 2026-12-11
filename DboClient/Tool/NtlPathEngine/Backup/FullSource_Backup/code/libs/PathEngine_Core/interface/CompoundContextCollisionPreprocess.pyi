# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CompoundContextCollisionPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CompoundContextCollisionPreprocess.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COMPOUND_CONTEXT_COLLISION_PREPROCESS_INCLUDED  (preprocessor? i barely know her)
COMPOUND_CONTEXT_COLLISION_PREPROCESS_INCLUDED = True

from libs.PathEngine_Core.interface.ContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iCollisionTester import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")

class cCompoundCCP_ShapesInFaceIterator:
    # public:  (we are all consenting adults here)

    self._faceIndex: "tSigned32" = None
    self._preprocessIndex: "tSigned32" = None
    self._indexInFace: "tSigned32" = None

class cCompoundContextCollisionPreprocess(iLineCollisionTester, iPointCollisionTester):
    self._numberOfPreprocesses: "tSigned32" = None
    self._preprocessArray = [None] * 4  # was cHandle<cContextCollisionPreprocess>[4]
    self._firstIndexArray = [None] * 5  # was tSigned32[5]
    list >* _preprocessVector
    self._firstIndexVector: "list" = None

    def preprocessPtr(self) -> "cHandle<cContextCollisionPreprocess>": ...
    def preprocessPtr(self) -> "cHandle<cContextCollisionPreprocess>": ...
    def firstIndexPtr(self) -> "tSigned32": ...
    def firstIndexPtr(self) -> "tSigned32": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def addPreprocess(self, preprocess) -> None: ...

    def size(self) -> "tSigned32": ...

    # shapes iteration
    #    typedef cCompoundCCP_ShapesIterator tShapesIterator;
    #    static void initShapesIterator(tShapesIterator& it);
    #    bool nextShape(tShapesIterator& it, tSigned32& index, const cLocalisedConvexShape*& shapePtr) const;
    #    bool nextShape(tShapesIterator& it, tSigned32& index, const cLocalisedConvexShape*& shapePtr) const;

    # shapes in face iteration
    tShapesInFaceIterator = cCompoundCCP_ShapesInFaceIterator
    def initShapesInFaceIterator(self, faceIndex, it) -> None: ...
    def nextShapeInFace(self, it, index, shapePtr) -> "bool": ...
    def nextShapeInFace(self, it, shapePtr) -> "bool": ...
    def nextShapeInFace(self, it, index, shapePtr, agentPtr) -> "bool": ...

    def testPointCollision_IgnoringOneAgent(self, p, agentToIgnore) -> "bool": ...
    def getAllAgentsOverlapped(self, p, resultsBuffer) -> "tSigned32": ...
    def firstCollision(self, startF, line, collides, distanceAlong, collidingLine, collidingAgent) -> None: ...
    def firstCollision(self, startF, line, startFraction, endFraction, collides, distanceAlong, collidingLine, collidingAgent) -> None: ...

    # interface for iPointCollisionTester

    def testPointCollision(self, qc, f, p) -> "bool": ...
    def testPointCollision(self, qc, f, p) -> "bool": ...

    # interface for iLineCollisionTester

    def testCollision(self, qc, from, to) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line) -> "bool": ...
    def testCollisionToXY(self, qc, startF, line, endF) -> "bool": ...
    def testForSnagsToSegmentEnd(self, qc, segmentLine, approximation) -> "bool": ...

# #endif
