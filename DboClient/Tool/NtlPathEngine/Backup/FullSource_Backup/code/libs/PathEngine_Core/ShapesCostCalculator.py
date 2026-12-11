# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapesCostCalculator.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ShapesCostCalculator.cpp` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ShapesCostCalculator import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from platform_common.SquareRoot import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)

tFace: "static" = None
def ResolveFaceForIntersection_DoesntExit(f, traverseLine, intersectLine):
    cPoint_PointLike target(traverseLine.end())
    crossed: "tEdge" = None
    while TraverseToTarget_SI<tMesh>(f, traverseLine, target, crossed):
        side = traverseLine.intersectionOrder_Anticlockwise(intersectLine, GetEdgeLine(crossed.twin()))
        if EdgeHasPriority_SI(crossed):
            if side != SIDE_RIGHT:
                return crossed.face()
        else:
            if side == SIDE_LEFT:
                return crossed.face()
    return f

float
def checkExitAndCalculateCost(self, from, to, segmentLineReversed, segmentDistance, startFraction, i):
    distanceInDirection: "float" = None
    if _directionLengths[i] != 0.:
        tLine l(from.p, from.p + _directions[i].right90())
        if l.side(to) != SIDE_LEFT:
            # travelling away from (or at right angles to) direction for cost
            return 0.
        travelDirection = to - from.p
        distanceInDirection = tMultiplier.asFloat(travelDirection.dotProduct(_directions[i]))
        distanceInDirection /= _directionLengths[i]
    else:
        # no direction associated with this cost
        distanceInDirection = segmentDistance

    endFraction = 1.
    collidingLineIndex: "tSigned32" = None
    if _shapeSet[i].poly().lineCollides2D(segmentLineReversed.start(), segmentLineReversed.axis(), collidingLineIndex):
        # get distance to exit
        intersectLine = _shapeSet[i].poly().getBoundaryLine(collidingLineIndex)
        cAxisFraction fraction(segmentLineReversed, intersectLine)
        endFraction -= fraction.asFloat()

    assertD(endFraction >= startFraction)
    return distanceInDirection * (endFraction - startFraction) * _costs[i]

void
def push_back(self, shape, cost, direction):
    assertD(cost > 0.)
    _shapeSet.push_back(shape)
    _costs.push_back(cost)
    _directions.push_back(direction)
    directionLength = 0.
    if direction != tPoint(0,0,0):
        directionLengthSquared = tMultiplier.asFloat(direction.lengthSquared())
        directionLength = SquareRoot(directionLengthSquared)
        assertD(directionLength > 0.)  # minimum length for a non-zero vector is 1 unit
    _directionLengths.push_back(directionLength)

#void
#cShapesCostCalculator::swapOut(tSigned32 index)
#{
#    _shapeSet.swapOut(index);
#    SwapOut(_costs, index);
#    SwapOut(_directions, index);
#    SwapOut(_directionLengths, index);
#}

void
def setCompleted(self):
    _shapeSet.setCompleted()

float
def calculate(self, qc, from, to, blocked):
    blocked = False
    result = 0.
    if from.p == to:
        return result

    cBitVector isOverlapped(_shapeSet.size(), False)
    GetAllShapesOverlapped_AgainstShapeSet(_shapeSet, from, isOverlapped)

    tLine segmentLineReversed(to, from.p)
    segmentDistance = SquareRoot(tMultiplier.asFloat(segmentLineReversed.axis().lengthSquared()))

    # for overlapped agents, we need only check if the line exits the shape in 2d
    # and add costs for each overlapped agent accordingly

    i: "tSigned32" = None
    for i in range(0, _shapeSet.size()):
        if not isOverlapped[i]:
            continue
        result += checkExitAndCalculateCost(from, to, segmentLineReversed, segmentDistance, 0., i)

    # costs for shapes entered partway along the segment

    shapeChecked = isOverlapped  # shapes that overlap the start point cant be entered
    tLine segmentLine(from.p, to)
    cPoint_PointLike target(to)

    f = from.f
    edgeCrossed: "tEdge" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "tSigned32" = None
        for i in range(0, _shapeSet.shapesInFace(f.index())):
            shapeIndex = _shapeSet.indexForShapeInFace(f.index(), i)
            if shapeChecked[shapeIndex]:
                continue
            shapeChecked.setBit(shapeIndex, True)

            collidingLineIndex: "tSigned32" = None
            if not _shapeSet[shapeIndex].poly().lineCollides2D(segmentLine.start(), segmentLine.axis(), collidingLineIndex):
                continue

            intersectLine = _shapeSet[shapeIndex].poly().getBoundaryLine(collidingLineIndex)
            intersectF = ResolveFaceForIntersection_DoesntExit(from.f, segmentLine, intersectLine)
            if not _shapeSet[shapeIndex].overlapsFace(intersectF.index()):
                continue

            cAxisFraction startFraction(segmentLine, intersectLine)
            result += checkExitAndCalculateCost(from, to, segmentLineReversed, segmentDistance, startFraction.asFloat(), shapeIndex)
    while TraverseToTarget_SI<tMesh>(f, segmentLine, target, edgeCrossed):


        return result
