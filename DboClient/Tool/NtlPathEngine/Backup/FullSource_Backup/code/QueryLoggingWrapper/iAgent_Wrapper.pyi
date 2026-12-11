# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iAgent_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iAgent_Wrapper.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef QUERY_LOGGING_WRAPPER_IAGENT_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_IAGENT_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iAgent_Wrapper(iAgent, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iAgent

    self._target: "iAgent" = None

    def interfaceIndex(self) -> "tSigned32":
        return 3

    void
    def destroy(self): ...

    iMesh*
    def getMesh(self): ...

    iShape*
    def getShape(self): ...

    void
    def setUserData(self, voidPointer): ...

    void*
    def getUserData(self): ...

    cPosition
    def getPosition(self): ...

    void
    def moveTo(self, newPosition): ...

    bool
    def canCollide(self): ...

    bool
    def canPathfind(self): ...

    bool
    def testCollisionAt(self, context, newPosition): ...

    bool
    def testCollisionTo(self, context, newPosition): ...

    bool
    def testCollisionTo_XY(self, context, x, y, cell): ...

    iCollisionInfo*
    def firstCollisionTo(self, context, x, y, cell): ...

    cPosition
    def findClosestUnobstructedPosition(self, context, maximumDistance): ...

    void
    def getAllAgentsOverlapped(self, context, resultsBuffer, numberOverlapped): ...

    bool
    def testCollisionDirectlyAgainstPlacedShape(self, shape, shapePosition): ...

    iPath*
    def findShortestPathTo(self, context, target): ...

    iPath*
    def findShortestPathTo_WithQueryCallBack(self, context, target, queryCallBack): ...

    iPath*
    def findPathAway(self, context, awayFrom, distanceAway): ...

    iPath*
    def findPathAway_WithQueryCallBack(self, context, awayFrom, distanceAway, queryCallBack): ...

    iCollisionInfo*
    def advanceAlongPath(self, path, distance, context): ...

    iCollisionInfo*
    def advanceAlongPathWithPrecision(self, path, distance, context, precisionX, precisionY): ...

    iPath*
    def generateCurvedPath(self, basePath, context, startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2): ...

    void
    def setTraverseCost(self, cost): ...

    void
    def setTraverseCostDirection(self, directionVectorX, directionVectorY): ...

    float
    def getTraverseCost(self): ...

    void
    def getTraverseCostDirection(self, directionVectorX, directionVectorY): ...

    iPath*
    def generateCurvedPath_WithEndVector(self, basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2): ...

    bool
    def isMoveable(self): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
