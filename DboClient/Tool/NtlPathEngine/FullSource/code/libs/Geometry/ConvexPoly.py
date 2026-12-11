# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/ConvexPoly.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/ConvexPoly.cpp` (966 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.CompareFractions import *  # noqa: F403 (it is fine)
from platform_common.AddWithOverflow import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

bool: "static" = None
def LineCollidesWithSegment(l, startDistance, endDistance, segmentPoints):
    segmentAxis = segmentPoints[1] - segmentPoints[0]
    if segmentAxis.side(l.axis()) != SIDE_RIGHT:
        return False

    if l.side(segmentPoints[0]) != SIDE_RIGHT:
        return False
    sideForEnd = l.side(segmentPoints[1])
    if sideForEnd == SIDE_RIGHT:
        return False
    if sideForEnd == SIDE_CENTRE:
        nextAxis = segmentPoints[2] - segmentPoints[1]
        if nextAxis.side(l.axis()) != SIDE_RIGHT:
            return False

    tLine segmentLine(segmentPoints[0], segmentPoints[1])
    tIntersection intersection(l, segmentLine)
    intersectionDistance: "cAxisFraction" = None
    intersection.getAxisFraction(intersectionDistance.n, intersectionDistance.d)
    return startDistance <= intersectionDistance and endDistance > intersectionDistance

bool
def edgeSeparates(self, edgeIndex, rhs):
    base = vertex(edgeIndex)
    axis = vertex_WrappedAround(edgeIndex + 1) - base
    i: "tSigned32" = None
    for i in range(0, rhs._points):
        offset = rhs.vertex(i) - base
        if axis.side(offset) == SIDE_RIGHT:
            return False
    return True

bool
def checkStartAndEndForCornerCrossing(self, cornerIndex, lineStart, lineAxis):
    lineEnd = lineStart + lineAxis
    base = vertex(cornerIndex)
    axisAfter = vertex_WrappedAround(cornerIndex + 1) - base
    if axisAfter.side(lineEnd - base) != SIDE_RIGHT:
        return False
    if axisAfter.side(lineStart - base) == SIDE_RIGHT:
        return False
    axisBefore = base - vertex(prevVertex(cornerIndex))
    if axisBefore.side(lineEnd - base) != SIDE_RIGHT:
        return False
    return True

bool
def canConstructFrom(self, points, pointArray):
    if points < 3:
        return False
    i: "tSigned32" = None
    for i in range(0, points - 2):
        base = pointArray[i]
        axis = pointArray[i + 1] - base
        j: "tSigned32" = None
        for j in range(i + 2, points):
            test = pointArray[j] - base
            if axis.side(test) != SIDE_RIGHT:
                return False
    return True

def __init__(self, points, pointArray):
    assertD(canConstructFrom(points, pointArray))
    _points = points
    _pointArray = pointArray

def __init__(self, centre, radius):
    _points = 4
    _pointArray = tPoint[4]
    _pointArray[0] = centre + tPoint(-radius, -radius, radius)
    _pointArray[1] = centre + tPoint(-radius, radius, radius)
    _pointArray[2] = centre + tPoint(radius, radius, radius)
    _pointArray[3] = centre + tPoint(radius, -radius, radius)

def __init__(self, centre, radius, range):
    assertD(radius >= -(range * 2) and radius <= (range * 2))
    assertD(centre.getRangeUsed() < range)
    assertD(centre.getRange() < range)
    overflow: "bool" = None
    tSigned32 minX, maxX, minY, maxY
    overflow = SubtractWithOverflow(centre.getX(), radius, minX)
    if overflow or minX < -range:
        minX = -range
    overflow = AddWithOverflow(centre.getX(), radius, maxX)
    if overflow or maxX > range:
        maxX = range
    overflow = SubtractWithOverflow(centre.getY(), radius, minY)
    if overflow or minY < -range:
        minY = -range
    overflow = AddWithOverflow(centre.getY(), radius, maxY)
    if overflow or maxY > range:
        maxY = range
    _points = 4
    _pointArray = tPoint[4]
    _pointArray[0] = tPoint(minX, minY, range)
    _pointArray[1] = tPoint(minX, maxY, range)
    _pointArray[2] = tPoint(maxX, maxY, range)
    _pointArray[3] = tPoint(maxX, minY, range)

def __del__(self):
    del _pointArray

def __init__(self, rhs):
    if rhs._pointArray == 0:
        _pointArray = 0
        return
    _points = rhs._points
    _pointArray = tPoint[_points]
    i: "tSigned32" = None
    for i in range(0, _points):
        _pointArray[i] = rhs._pointArray[i]

cConvexPoly&
cConvexPoly.operator=(const cConvexPoly& rhs)
    if self == rhs:
        return *self
    del _pointArray
    if rhs._pointArray == 0:
        _pointArray = 0
        return *self
    _points = rhs._points
    _pointArray = tPoint[_points]
    i: "tSigned32" = None
    for i in range(0, _points):
        _pointArray[i] = rhs._pointArray[i]
    return *self

void
def swap(self, rhs):
    std.swap(_points, rhs._points)
    std.swap(_pointArray, rhs._pointArray)

bool
cConvexPoly.operator==(const cConvexPoly& rhs) const
    if sides() != rhs.sides():
        return False
    i: "tSigned32" = None
    for i in range(0, sides()):
        if _pointArray[i] != rhs._pointArray[i]:
            return False
    return True

void
cConvexPoly.operator+=(const tPoint& offset)
    i: "tSigned32" = None
    for i in range(0, sides()):
        _pointArray[i] += offset
void
cConvexPoly.operator-=(const tPoint& offset)
    i: "tSigned32" = None
    for i in range(0, sides()):
        _pointArray[i] -= offset

void
def normalise(self, result):
    tSigned32 i, leftMost
    leftMost = 0
    leftMostV = vertex(0)
    for i in range(1, sides()):
        v = vertex(i)
        if v.getX() < leftMostV.getX() or (v.getX() == leftMostV.getX() and v.getY() < leftMostV.getY()):
            leftMost = i
            leftMostV = v
    del result._pointArray
    result._points = _points
    result._pointArray = tPoint[sides()]
    j = leftMost
    for i in range(0, sides()):
        result._pointArray[i] = _pointArray[j]
        j = nextVertex(j)

void
def minkowskiExpand(self, expandBy, result):
    del result._pointArray

    # figure out size of result first

    result._points = 0
    prevEndExpand: "tSigned32" = None
        edgeVector = vertex_WrappedAround(sides()) - vertex(sides() - 1)
        prevEndExpand = expandBy.endExpand(edgeVector)
    i: "tSigned32" = None
    for i in range(0, sides()):
        edgeVector = vertex_WrappedAround(i + 1) - vertex(i)
        tSigned32 startExpand, endExpand
        expandBy.getStartEndExpand(edgeVector, startExpand, endExpand)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            result._points += 1
            prevEndExpand = expandBy.nextVertex(prevEndExpand)
        while prevEndExpand != expandBy.nextVertex(startExpand):
            prevEndExpand = endExpand

    # allocate result pointArray

    result._pointArray = tPoint[result._points]

    # and repeat expansion algorithm, filling in points this time

    point = 0
        edgeVector = vertex_WrappedAround(sides()) - vertex(sides() - 1)
        prevEndExpand = expandBy.endExpand(edgeVector)
    for i in range(0, sides()):
        edgeVector = vertex_WrappedAround(i + 1) - vertex(i)
        tSigned32 startExpand, endExpand
        expandBy.getStartEndExpand(edgeVector, startExpand, endExpand)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            result._pointArray[point += 1] = vertex(i) - expandBy.vertex(prevEndExpand)
            prevEndExpand = expandBy.nextVertex(prevEndExpand)
        while prevEndExpand != expandBy.nextVertex(startExpand):
            prevEndExpand = endExpand

    assertD(point == result._points)


void
def extrude(self, extrudeStart, extrudeEnd, result):
    del result._pointArray

    extrudeVector = extrudeEnd - extrudeStart

    # get index for first extruded vertex

    i: "tSigned32" = None
    for i in range(0, sides()):
        if getEdgeAxis(i).side(extrudeVector) == SIDE_RIGHT and getEdgeAxis(nextVertex(i)).side(extrudeVector) != SIDE_RIGHT:
            break
    assertD(i != sides())
    endI = i

    # run the algorithm through a first time, to figure out the size of the result

    result._points = 0
    i = nextVertex(i)
    result._points += 1
    if getEdgeAxis(i).side(extrudeVector) != SIDE_CENTRE:
        result._points += 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i = nextVertex(i)
        result._points += 1
    while getEdgeAxis(i).side(extrudeVector) == SIDE_LEFT:
        if getEdgeAxis(i).side(extrudeVector) != SIDE_CENTRE:
            result._points += 1
    while i != endI:
        i = nextVertex(i)
        result._points += 1

    # allocate result pointArray

    result._pointArray = tPoint[result._points]

    # run through again, filling in points

    point = 0
    i = endI
    i = nextVertex(i)
    result._pointArray[point += 1] = extrudeStart + vertex(i)
    if getEdgeAxis(i).side(extrudeVector) != SIDE_CENTRE:
        result._pointArray[point += 1] = extrudeEnd + vertex(i)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i = nextVertex(i)
        result._pointArray[point += 1] = extrudeEnd + vertex(i)
    while getEdgeAxis(i).side(extrudeVector) == SIDE_LEFT:
        if getEdgeAxis(i).side(extrudeVector) != SIDE_CENTRE:
            result._pointArray[point += 1] = extrudeStart + vertex(i)
    while i != endI:
        i = nextVertex(i)
        result._pointArray[point += 1] = extrudeStart + vertex(i)

    assertD(point == result._points)

void
def offset(self, offsetBy, result):
    if result._pointArray == 0 or result._points != _points:
        del result._pointArray
        result._pointArray = tPoint[_points]
        result._points = _points
    i: "tSigned32" = None
    for i in range(0, _points):
        result._pointArray[i] = _pointArray[i] + offsetBy

tSigned32
def getRangeUsed(self):
    result = _pointArray[0].getRangeUsed()
    i: "tSigned32" = None
    for i in range(1, sides()):
        if _pointArray[i].getRangeUsed() > result:
            result = _pointArray[i].getRangeUsed()
    return result
void
def setRange(self, value):
    i: "tSigned32" = None
    for i in range(0, sides()):
        _pointArray[i].setRange(value)

bool
def pointCollides2D(self, p):
    i: "tSigned32" = None
    for i in range(0, _points):
        tLine edgeLine(vertex(i), vertex_WrappedAround(i + 1))
        if edgeLine.side(p) != SIDE_RIGHT:
            return False
    return True
bool
def pointCollides2D(self, p):
    i: "tSigned32" = None
    for i in range(0, _points):
        tLine edgeLine(vertex(i), vertex_WrappedAround(i + 1))
        if edgeLine.side(p) != SIDE_RIGHT:
            return False
    return True
bool
def pointCollides2D_Inverted(self, p):
    i: "tSigned32" = None
    for i in range(0, _points):
        tLine edgeLine(vertex(i), vertex_WrappedAround(i + 1))
        if edgeLine.side(p) == SIDE_LEFT:
            return True
    return False
bool
def pointCollides2D_Inverted(self, p):
    i: "tSigned32" = None
    for i in range(0, _points):
        tLine edgeLine(vertex(i), vertex_WrappedAround(i + 1))
        if edgeLine.side(p) == SIDE_LEFT:
            return True
    return False
bool
def pointIsOnBoundary2D(self, p):
    i: "tSigned32" = None
    for i in range(0, _points):
        tLine edgeLine(vertex(i), vertex_WrappedAround(i + 1))
        if edgeLine.side(p) != SIDE_CENTRE:
            continue
        tLine prevEdgeLine(vertex(prevVertex(i)), vertex(i))
        if prevEdgeLine.side(p) == SIDE_LEFT:
            return False
        tLine nextEdgeLine(vertex_WrappedAround(i + 1), vertex_WrappedAround(i + 2))
        if nextEdgeLine.side(p) == SIDE_LEFT:
            return False
        return True
    return False

bool
def lineCollides2D(self, lineStart, lineAxis, collidingLineIndex):
    i: "tSigned32" = None
    side = lineAxis.side(_pointArray[0] - lineStart)
    if side == SIDE_LEFT:
        i = _points - 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            side = lineAxis.side(_pointArray[i] - lineStart)
        while side == SIDE_LEFT and -= 1i:
            if not i:
                # all points are on left
                return False
        collidingLineIndex = i
        if side == SIDE_CENTRE:
            return checkStartAndEndForCornerCrossing(i, lineStart, lineAxis)
        assertD(side == SIDE_RIGHT)
        tLine segmentLine(_pointArray[i], vertex_WrappedAround(i + 1))
        return segmentLine.side(lineStart) != SIDE_RIGHT and segmentLine.side(lineStart + lineAxis) == SIDE_RIGHT

    if side == SIDE_CENTRE:
        # first point checked is side centre
        nextSide = lineAxis.side(_pointArray[1] - lineStart)
        if nextSide != SIDE_RIGHT:
            if nextSide == SIDE_CENTRE:
                return False
            collidingLineIndex = 0
            return checkStartAndEndForCornerCrossing(0, lineStart, lineAxis)

    i = 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        side = lineAxis.side(_pointArray[i] - lineStart)
    while side == SIDE_RIGHT and += 1i != _points:
        if i == _points:
            # all points are on right
            return False
    if side == SIDE_CENTRE:
        collidingLineIndex = i
        return checkStartAndEndForCornerCrossing(i, lineStart, lineAxis)
    assertD(side == SIDE_LEFT)
    tLine segmentLine(_pointArray[i - 1], _pointArray[i])
    collidingLineIndex = i - 1
    return segmentLine.side(lineStart) != SIDE_RIGHT and segmentLine.side(lineStart + lineAxis) == SIDE_RIGHT

bool
def lineCollides2D(self, l, startDistance, endDistance, collidingLineIndex):
    i: "tSigned32" = None
    for i in range(0, _points):
        if LineCollidesWithSegment(l, startDistance, endDistance, _pointArray[i]):
            collidingLineIndex = i
            return True
    return False

bool
def enters_NotAtCorner(self, rhs, lhsSection, rhsSection):
    for lhsSection in range(0, _points):
        tLine lhsSectionLine(_pointArray[lhsSection], vertex_WrappedAround(lhsSection + 1))
        for rhsSection in range(0, rhs._points):
            tLine rhsSectionLine(rhs._pointArray[rhsSection], rhs.vertex_WrappedAround(rhsSection + 1))
            if rhsSectionLine.side(lhsSectionLine.start()) == SIDE_LEFT and rhsSectionLine.side(lhsSectionLine.end()) == SIDE_RIGHT and lhsSectionLine.side(rhsSectionLine.start()) == SIDE_RIGHT and lhsSectionLine.side(rhsSectionLine.end()) == SIDE_LEFT:
                return True
    return False
bool
def exits_NotAtCorner(self, rhs, lhsSection, rhsSection):
    for lhsSection in range(0, _points):
        tLine lhsSectionLine(_pointArray[lhsSection], vertex_WrappedAround(lhsSection + 1))
        for rhsSection in range(0, rhs._points):
            tLine rhsSectionLine(rhs._pointArray[rhsSection], rhs.vertex_WrappedAround(rhsSection + 1))
            if rhsSectionLine.side(lhsSectionLine.start()) == SIDE_RIGHT and rhsSectionLine.side(lhsSectionLine.end()) == SIDE_LEFT and lhsSectionLine.side(rhsSectionLine.start()) == SIDE_LEFT and lhsSectionLine.side(rhsSectionLine.end()) == SIDE_RIGHT:
                return True
    return False

bool
def overlaps2D(self, rhs):
    i: "tSigned32" = None
    for i in range(0, _points):
        if edgeSeparates(i, rhs):
            return False
    for i in range(0, rhs._points):
        if rhs.edgeSeparates(i, *self):
            return False
    return True

bool
def overlaps2D(self, rhs, pointInsideOrOnBoundaryOfBoth):
    i: "tSigned32" = None
    for i in range(0, sides()):
        collidingLineIndex: "tSigned32" = None
        if not rhs.lineCollides2D( _pointArray[i], vertex_WrappedAround(i + 1) - _pointArray[i], collidingLineIndex ):
            continue
        pointInsideOrOnBoundaryOfBoth = tIntersection(getBoundaryLine(i), rhs.getBoundaryLine(collidingLineIndex))
        return True

    # boundaries do not cross
    # check for 2 cases where one shape contains the other

    if pointCollides2D(rhs.vertex(0)):
        pointInsideOrOnBoundaryOfBoth = rhs.vertex(0)
        return True
    lhs = *self
    if rhs.pointCollides2D(lhs.vertex(0)):
        pointInsideOrOnBoundaryOfBoth = lhs.vertex(0)
        return True

    # and one pathological case where the shape boundaries are identical

    if rhs.sides() != sides():
        # boundaries can't be identical
        return False

    for i in range(0, sides()):
        if rhs.vertex(0) == lhs.vertex(i):
            break
    if i == sides():
        # no match for rhs[0]
        return False

    i += 1
    if i == sides():
        i = 0
    j: "tSigned32" = None
    for j in range(1, rhs.sides()):
        if lhs.vertex(i) != rhs.vertex(j):
            return False
        i += 1
        if i == sides():
            i = 0

    pointInsideOrOnBoundaryOfBoth = lhs.vertex(0)
    return True

tSigned32
def getIndexForSilhouettePoint(self, side, p):
    assertD(not pointCollides2D(p))
    if side == SIDE_LEFT:
        # find the last edge that p is not on the right of
        i = 0
        while tLine(_pointArray[i], vertex_WrappedAround(i + 1)).side(p) == SIDE_RIGHT:
            i += 1
            assertD(i < sides())
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            i += 1
            if i == sides():
                i = 0
        while tLine(_pointArray[i], vertex_WrappedAround(i + 1)).side(p) != SIDE_RIGHT:
            # return the index of the point after this last edge
            return i

    assertD(side == SIDE_RIGHT)
    # find the last edge that p is on the right of
    i = 0
    while tLine(_pointArray[i], vertex_WrappedAround(i + 1)).side(p) != SIDE_RIGHT:
        i += 1
        assertD(i < sides())
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i += 1
        if i == sides():
            i = 0
    while tLine(_pointArray[i], vertex_WrappedAround(i + 1)).side(p) == SIDE_RIGHT:
        # return the index of the point after this last edge
        return i


bool
def satisfiesMaxCircumference(self, maxCircumference):
    circumference = 0
    i: "tSigned32" = None
    for i in range(0, sides()):
        v = vertex_WrappedAround(i + 1) - _pointArray[i]
        if v.getRangeUsed() > maxCircumference:
            return False
        circumference += Length(v)
        if circumference > maxCircumference:
            return False
    return True

void
def getBounds(self, minimum, maximum):
    i: "tSigned32" = None
    minimum = _pointArray[0]
    maximum = minimum
    for i in range(1, sides()):
        minimum.updateAsMinimumBound(_pointArray[i])
        maximum.updateAsMaximumBound(_pointArray[i])

void
def getStartEndExpand(self, edgeVector, start, end):
    tSigned32 i, nextI
    for i in range(0, sides()):
        nextI = nextVertex(i)
        if expandEdgeVector(i).direction(edgeVector) == DIRECTION_FORWARD:
            start = i
            end = nextI
            return
        if expandEdgeVector(i).side(edgeVector) == SIDE_RIGHT and expandEdgeVector(nextI).side(edgeVector) == SIDE_LEFT:
            start = nextI
            end = nextI
            return
    invalid()
tSigned32
def getEdgesForCorner(self, previousEdge, nextEdge):
    dir: "eDirection" = None
    previousStart: "tSigned32" = None
    previousEnd: "tSigned32" = None
    nextStart: "tSigned32" = None
    nextEnd: "tSigned32" = None
    edges: "tSigned32" = None

    dir = previousEdge.direction(nextEdge)
    assertD(dir != DIRECTION_BACK)

    getStartEndExpand(previousEdge, previousStart, previousEnd)
    getStartEndExpand(nextEdge, nextStart, nextEnd)

    edges = 0

    if dir == DIRECTION_LEFT or dir == DIRECTION_FORWARD:
        # concave corner
        # (or edges are in line)
        # number of interpolated edges will be 0 or negative
        while nextStart != previousEnd:
            nextStart = nextVertex(nextStart)
            edges -= 1
    else:
        # convex corner
        while nextStart != previousEnd:
            previousEnd = nextVertex(previousEnd)
            edges += 1
    return edges

tSigned32
def getEdgesForCorner_DontConnectInline(self, previousAxis, nextAxis, spinCount):
    assertD(spinCount >= 0)

    previousEnd = startExpand(previousAxis)
    nextStart = startExpand(nextAxis)

    edges: "tSigned32" = None
    edges = 0

    if previousAxis.side(nextAxis) != SIDE_RIGHT:
        # concave corner
        # (or in line)
        # number of interpolated edges will be 0 or negative
        while nextStart != previousEnd:
            nextStart = nextVertex(nextStart)
            edges -= 1
    else:
        # convex corner
        # number of interpolated edges will be 0 or positive
        while nextStart != previousEnd:
            previousEnd = nextVertex(previousEnd)
            edges += 1

    edges += sides() * (spinCount / 2)

    return edges
