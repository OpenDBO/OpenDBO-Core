# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/Mesh3DCostCalculator.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/Mesh3DCostCalculator.cpp` (225 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Mesh3DCostCalculator import *  # noqa: F403 (it is fine)
from interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.ElementsTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)

float: "static" = None
def GetCrossingRatio(line, lineLength, fromEl, toEl):
    assertD(not toEl.isVertex())
    if fromEl.isVertex():
        v = fromEl.asVertex()
        vertexP = GetVertexPoint(v)
        distanceToVertex = SquareRoot(tMultiplier.asFloat((vertexP - line.start()).lengthSquared()))
        return distanceToVertex / lineLength
    if fromEl.isEdge():
        assertD(toEl.isFace())
        cAxisFraction af(line, GetEdgeLine(fromEl.asEdge()))
        return af.asFloat()
    assertD(toEl.isEdge())
    cAxisFraction af(line, GetEdgeLine(toEl.asEdge()))
    return af.asFloat()

tFace_3D
def getFaceWithLowestCost(self, el):
    match el.type():
        case _:
            invalid()  # vertex case not supported - these are skipped in the main loop, below
        case bMeshElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return el.asFace()
        case bMeshElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            f1 = el.asEdge().face()
            f2 = el.asEdge().twin().face()
            if _costs[_surfaceTypes[f1.index()]] == -1.:
                return f2
            if _costs[_surfaceTypes[f2.index()]] == -1.:
                return f1
            if _costs[_surfaceTypes[f1.index()]] < _costs[_surfaceTypes[f2.index()]]:
                return f1
            return f2

def __init__(self, tto, surfaceTypes, costs, costDirections):
    _tto(tto),
_surfaceTypes(surfaceTypes),
_costs(costs),
_costDirections(costDirections),
_directionLengths(costDirections.size(), 0.)
    i: "tSigned32" = None
    for i in range(0, SizeL(_costDirections)):
        if _costs[i] == 0.:
            # to prevent 'false crossings' being detected
            # for direction changes between areas of no cost
            _costDirections[i] = tPoint(0,0,0)
            continue
        if _costDirections[i] == tPoint(0,0,0):
            continue
        directionLengthSquared = tMultiplier.asFloat(_costDirections[i].lengthSquared())
        _directionLengths[i] = SquareRoot(directionLengthSquared)
        assertD(_directionLengths[i] > 0.)  # minimum length for a non-zero vector is 1 unit

float
def calculate(self, qc, from, to, blocked):
    blocked = False
    if from.p == to:
        return 0.

    tLine l(from.p, to)

    overlappingF = _tto.translate(from.f, from.p)
    el3D = ElementForPointInOverlappingFace<tMesh_3D>(overlappingF, from.p)

    if el3D.isVertex():
        el3D = NextElementAlongLine(el3D, l)

    f = getFaceWithLowestCost(el3D)

    currentSurfaceType = _surfaceTypes[f.index()]
    startRatio = 0.

    segmentDistance = SquareRoot(tMultiplier.asFloat(l.axis().lengthSquared()))

    result = 0.

    while not ElementContainsPoint(el3D, to):
        previousEl3D = el3D
        el3D = NextElementAlongLine(el3D, l)

        if el3D.type() == bMeshElement.VERTEX:
            continue

        previousF = f
        f = getFaceWithLowestCost(el3D)
        previousSurfaceType = currentSurfaceType
        currentSurfaceType = _surfaceTypes[f.index()]
        if previousSurfaceType == currentSurfaceType:
            continue
        if _costs[previousSurfaceType] == _costs[currentSurfaceType] and _costDirections[previousSurfaceType] == _costDirections[currentSurfaceType]:
            continue

        # crosses to a region with different cost

        crossingRatio = GetCrossingRatio(l, segmentDistance, previousEl3D, el3D)

        if _costs[previousSurfaceType] != 0.:
            distanceInDirection: "float" = None
            if _directionLengths[previousSurfaceType] != 0.:
                tLine l(from.p, from.p + _costDirections[previousSurfaceType].right90())
                if l.side(to) != SIDE_LEFT:
                    # travelling away from (or at right angles to) direction for cost
                    startRatio = crossingRatio  #... optimise - only need to calculate this if next segment actually has a cost
                    continue
                travelDirection = to - from.p
                distanceInDirection = tMultiplier.asFloat(travelDirection.dotProduct(_costDirections[previousSurfaceType]))
                distanceInDirection /= _directionLengths[previousSurfaceType]
            else:
                # no direction associated with this cost
                distanceInDirection = segmentDistance

            assertD(crossingRatio >= startRatio)
            if _costs[previousSurfaceType] == -1.:
                blocked = True
                return 0.
            result += distanceInDirection * (crossingRatio - startRatio) * _costs[previousSurfaceType]
        startRatio = crossingRatio

    if _costs[currentSurfaceType] != 0.:
        distanceInDirection: "float" = None
        if _directionLengths[currentSurfaceType] != 0.:
            tLine l(from.p, from.p + _costDirections[currentSurfaceType].right90())
            if l.side(to) != SIDE_LEFT:
                # travelling away from (or at right angles to) direction for cost
                return result
            travelDirection = to - from.p
            distanceInDirection = tMultiplier.asFloat(travelDirection.dotProduct(_costDirections[currentSurfaceType]))
            distanceInDirection /= _directionLengths[currentSurfaceType]
        else:
            # no direction associated with this cost
            distanceInDirection = segmentDistance

        assertD(1. >= startRatio)
        if _costs[currentSurfaceType] == -1.:
            blocked = True
            return 0.
        result += distanceInDirection * (1. - startRatio) * _costs[currentSurfaceType]

    return result
