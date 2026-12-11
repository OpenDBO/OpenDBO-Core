# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph_DynamicComponent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph_DynamicComponent.h` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef GRAPH__DYNAMIC_COMPONENT_INCLUDED  (preprocessor? i barely know her)
GRAPH__DYNAMIC_COMPONENT_INCLUDED = True

from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from interface.CombinedCostCalculator import *  # noqa: F403 (it is fine)
from interface.CornerProvider import *  # noqa: F403 (it is fine)
from interface.ContextPathfindPreprocess import *  # noqa: F403 (it is fine)

class cGraph_DynamicComponent:
    self._cpp: "cContextPathfindPreprocess" = None
    self._corners: "cCornerProvider" = None
    self._shapeSet: "cLocalisedConvexShapeSet" = None
    const cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator>* _costCalculator
    tPoint _boundsMin, _boundsMax
    self._boundsValid: "bool" = None
    self._hardCorners: "tSigned32" = None
    self._obstacleIsAttached: "cBitVector" = None
    self._pointIsAttached: "cBitVector" = None

    # public:  (we are all consenting adults here)

    def __init__(self, cpp, attachObstacles):
        _cpp(cpp),
    _corners(cpp.refCornerProvider()),
    _shapeSet(cpp.refObstaclesAndSmallConvexOverlapped()),
    _costCalculator(cpp.getCostCalculator()),
    _boundsMin(cpp._boundsMin),
    _boundsMax(cpp._boundsMax),
    _boundsValid(cpp._boundsValid),
    _hardCorners(cpp._hardCorners),
    _obstacleIsAttached(cpp.numberOfObstacles(), attachObstacles),
    def _pointIsAttached(self, _hardCorners, attachObstacles):
        pass  # TODO(snake): port the rest of this

    # graph interface

    tSigned32
    def points(self):
        return _corners.size()

    void
    def attachObstacle(self, obstacleIndex):
        assertD(not _obstacleIsAttached[obstacleIndex])
        _obstacleIsAttached.setBit(obstacleIndex)
        i: "tSigned32" = None
        for i in range(obstacleFirstCorner(obstacleIndex), obstacleCornerAfter(obstacleIndex)):
            _pointIsAttached.setBit(i)

    def obstacleFirstCorner(self, obstacle) -> "tSigned32":
        return _cpp._obstacleFirstCorner[obstacle]
    def obstacleCornerAfter(self, obstacle) -> "tSigned32":
        return _cpp._obstacleFirstCorner[obstacle + 1]

    bool
    def pointIsAttached(self, pointIndex):
        if pointIndex >= _hardCorners:
            return True
        return _pointIsAttached[pointIndex]

    # point and corner info lookup

    tPoint
    def point(self, pointIndex):
        return _corners.cornerPoint(pointIndex)
    cInternalPosition
    def position(self, pointIndex):
        return cInternalPosition(_corners.cornerFace(pointIndex), _corners.cornerPoint(pointIndex))
    self.bool: "static" = None
    def pointIsCorner(self, pointIndex):
        return True
    tPoint
    def axisBefore(self, pointIndex):
        return _corners.axisBefore(pointIndex)
    tPoint
    def axisAfter(self, pointIndex):
        return _corners.axisAfter(pointIndex)

    tUnsigned32
    def getAdditionalCost(self, qc, from, to, blocked):
        if _costCalculator:
            return tUnsigned32(_costCalculator.calculate(qc, from, to, blocked))
        blocked = False
        return 0

    # collision

    bool
    def checkCollision(self, startF, line, blockingUnattachedIndex):
        if _boundsValid and not line.end().insideOrOnBounds(_boundsMin, _boundsMax):
            blockingUnattachedIndex = -1
            return True
        return CollisionToXY_AgainstShapeSet( _shapeSet, _obstacleIsAttached, startF, line, blockingUnattachedIndex )

    #bool
    #testLineCollision(cQueryContext& qc, const cInternalPosition& from, const cInternalPosition& to) const
    #{
    #    return _lineCollision.testCollision(qc, from, to);
    #}
    bool
    def testPointCollision(self, qc, p):
        #        return _pointCollision.testPointCollision(qc, p.f, p.p);
        #... should there be bounds checking here, also?
        return _shapeSet.testPointCollision(qc, p.f, p.p)

# #endif
