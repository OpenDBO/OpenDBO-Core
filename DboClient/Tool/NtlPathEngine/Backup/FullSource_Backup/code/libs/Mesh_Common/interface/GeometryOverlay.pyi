# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/GeometryOverlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/GeometryOverlay.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef GEOMETRY_OVERLAY_INCLUDED  (preprocessor? i barely know her)
GEOMETRY_OVERLAY_INCLUDED = True

from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class tMesh>  (duck typing has entered the chat)
class cNullGeometryOverlay:
    # public:  (we are all consenting adults here)
    def getEdgeLine(self, e) -> "tLine":
        return GetEdgeLine(e)
    def getEdgeAxis(self, e) -> "tPoint":
        return GetEdgeAxis(e)
    def getVertexPoint(self, e) -> "tPoint":
        return GetVertexPoint(e)

# template <class tMesh>  (duck typing has entered the chat)
class cNullGeometryOverlay_VertexIsIntersection:
    # public:  (we are all consenting adults here)
    def getEdgeLine(self, e) -> "tLine":
        return GetEdgeLine(e)
    def getEdgeAxis(self, e) -> "tPoint":
        return GetEdgeAxis(e)
    def getVertexPoint(self, e) -> "tIntersection":
        return GetVertexPoint(e)

# template <class tMesh>  (duck typing has entered the chat)
class cGeometryOverlay:
    list _edges
    self._lines: "list" = None

    # public:  (we are all consenting adults here)

    def pushBack(self, e, l) -> None:
        _edges.push_back(e)
        _lines.push_back(l)

    def getEdgeLine(self, e) -> "tLine":
        i: "tSigned32" = None
        for i in range(0, SizeL(_edges)):
            if e == _edges[i]:
                return _lines[i]
        return GetEdgeLine(e)
    def getEdgeAxis(self, e) -> "tPoint":
        i: "tSigned32" = None
        for i in range(0, SizeL(_edges)):
            if e == _edges[i]:
                return _lines[i].axis()
        return GetEdgeAxis(e)
    def getVertexPoint(self, e) -> "tIntersection":
        axisE = getEdgeAxis(e)
        typename tMesh.edge eIntersect = e
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            eIntersect = eIntersect.twin().next()
            assertD(eIntersect != e)
        while axisE.side(getEdgeAxis(eIntersect)) == SIDE_CENTRE:
            return tIntersection(getEdgeLine(e), getEdgeLine(eIntersect))

# #endif
