# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/ConvexPoly.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/ConvexPoly.h` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef GEOMETRY__CONVEX_POLYGON_INCLUDED  (preprocessor? i barely know her)
GEOMETRY__CONVEX_POLYGON_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cAxisFraction = object  # forward declaration (python: "what is a forward declaration")

class cConvexPoly:
    self._points: "tSigned32" = None
    self._pointArray: "tPoint" = None

    def edgeSeparates(self, edgeIndex, rhs) -> "bool": ...
    def checkStartAndEndForCornerCrossing(self, cornerIndex, lineStart, lineAxis) -> "bool": ...

    # public:  (we are all consenting adults here)

    def canConstructFrom(self, points, pointArray) -> "bool": ...

    # can be constructed empty to be used as the destination in combination methods
    # but an empty constructed instance is not valid for any other methods
    def __init__(self):
        _pointArray = 0
    def __init__(self, points, pointArray): ...  # ownership is taken here for pointArray, which must be allocated with the array version of new
    def __init__(self, centre, radius): ...  # constructs an axis aligned square
    def __init__(self, centre, radius, range): ...  # constructs an axis aligned square, clipped to the specified range
    def __del__(self): ...

    def __init__(self, rhs): ...
    self.operator = (const cConvexPoly& rhs)

    def swap(self, rhs) -> None: ...

    self.operator = =(const cConvexPoly& rhs) const

    void operator+=(const tPoint& offset)
    void operator-=(const tPoint& offset)
    #    cConvexPoly operator+(const tPoint& offset) const
    #    {
    #        cConvexPoly result(*this);
    #        result += offset;
    #        return result;
    #    }

    def normalise(self, result) -> None: ...
    def minkowskiExpand(self, expandBy, result) -> None: ...
    def extrude(self, extrudeStart, extrudeEnd, result) -> None: ...
    def offset(self, offsetBy, result) -> None: ...

    def getRangeUsed(self) -> "tSigned32": ...
    def setRange(self, value) -> None: ...

    # vertex and edge queries

    def sides(self) -> "tSigned32":
        return _points
    def vertex(self, index) -> "tPoint":
        return _pointArray[index]
    def vertex_WrappedAround(self, index) -> "tPoint":
        assertD(index >= 0)
        if index >= _points:
            index -= _points
            assertD(index < _points)
        return _pointArray[index]
    def getEdgeAxis(self, index) -> "tPoint":
        return vertex_WrappedAround(index + 1) - vertex(index)
    def getBoundaryLine(self, index) -> "tLine":
        return tLine(vertex(index), vertex_WrappedAround(index + 1))
    def getBoundaryLine_Reversed(self, index) -> "tLine":
        return tLine(vertex_WrappedAround(index + 1), vertex(index))
    def nextVertex(self, vertex) -> "tSigned32":
        if vertex == sides() - 1:
            return 0
        return vertex + 1
    def prevVertex(self, vertex) -> "tSigned32":
        if vertex == 0:
            return sides() - 1
        return vertex - 1

    # point collision methods

    def pointCollides2D(self, p) -> "bool": ...
    def pointCollides2D(self, p) -> "bool": ...
    def pointCollides2D_Inverted(self, p) -> "bool": ...
    def pointCollides2D_Inverted(self, p) -> "bool": ...
    def pointIsOnBoundary2D(self, p) -> "bool": ...

    # line collision methods

    def lineCollides2D(self, lineStart, lineAxis, collidingLineIndex) -> "bool": ...

    bool
    def lineCollides2D(self, l, startDistance, endDistance, collidingLineIndex): ...

    def enters_NotAtCorner(self, rhs, lhsSection, rhsSection) -> "bool": ...
    def exits_NotAtCorner(self, rhs, lhsSection, rhsSection) -> "bool": ...

    # other stuff from cPlacedConvexShape

    def overlaps2D(self, rhs) -> "bool": ...
    def overlaps2D(self, rhs, pointInsideOrOnBoundaryOfBoth) -> "bool": ...

    def getIndexForSilhouettePoint(self, side, p) -> "tSigned32": ...
    def satisfiesMaxCircumference(self, maxCircumference) -> "bool": ...

    def getBounds(self, minimum, maximum) -> None: ...

    # stuff to support minkowski expansion

    def expandEdgeVector(self, index) -> "tPoint":
        return vertex(index) - vertex(nextVertex(index))

    def getStartEndExpand(self, edgeVector, start, end) -> None: ...

    def endExpand(self, edgeVector) -> "tSigned32":
        tSigned32 start, end
        getStartEndExpand(edgeVector, start, end)
        return end
    #.... optimise
    def startExpand(self, edgeVector) -> "tSigned32":
        tSigned32 start, end
        getStartEndExpand(edgeVector, start, end)
        return start

    def getEdgesForCorner(self, previousEdge, nextEdge) -> "tSigned32": ...
    def getEdgesForCorner(self, previousAxis, nextAxis, spinCount) -> "tSigned32": ...
    def getEdgesForCorner_DontConnectInline(self, previousAxis, nextAxis, spinCount) -> "tSigned32": ...

# #endif
