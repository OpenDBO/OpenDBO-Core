# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/interface/tMesh_3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/interface/tMesh_3D.h` (249 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef TMESH_3D_INCLUDED  (preprocessor? i barely know her)
TMESH_3D_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Vector2F import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)
from common.TemplateMesh.VectorMesh import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

class cE3D:
    # public:  (we are all consenting adults here)

    self._z: "float" = None

    def __init__(self):
        _z = 0.
    def __init__(self, z):
        def _z(self, z):
            pass  # TODO(snake): port the rest of this

    def copyFrom(self, rhs) -> None:
        _z = rhs._z

    self.operator = =(const cE3D rhs) const
    bool operator!=(const cE3D rhs) const
        return not ((*self) == rhs)

    def getZ(self) -> "float":
        return _z
class cV3D:
    # public:  (we are all consenting adults here)

    tSigned32 _x, _y

    def __init__(self):
        _x = 0
        _y = 0
    def __init__(self, x, y):
        def _x(self, y):
            pass  # TODO(snake): port the rest of this
    def __init__(self, p):
        def _x(self, getY):
            pass  # TODO(snake): port the rest of this

    self.operator = =(const cV3D rhs) const
    bool operator!=(const cV3D rhs) const
        return not ((*self) == rhs)

    def getX(self) -> "tSigned32":
        return _x
    def getY(self) -> "tSigned32":
        return _y
    def getPoint(self) -> "tPoint":
        return tPoint(_x, _y, WORLD_RANGE)

class cF3D:
    self._external: "bool" = None

    # public:  (we are all consenting adults here)

    self._heightAtOrigin: "float" = None
    self._heightForX: "float" = None
    self._heightForY: "float" = None

    def __init__(self):
        _heightAtOrigin = 0.0
        _heightForX = 0.0
        _heightForY = 0.0
        _external = False

    def copyFrom(self, rhs) -> None:
        _external = rhs._external
        _heightAtOrigin = rhs._heightAtOrigin
        _heightForX = rhs._heightForX
        _heightForY = rhs._heightForY

    def setPlaneEquation(self, heightAtOrigin, heightForX, heightForY) -> None:
        _heightAtOrigin = heightAtOrigin
        _heightForX = heightForX
        _heightForY = heightForY

    self.operator = =(const cF3D rhs) const
    bool operator!=(const cF3D rhs) const
        return not ((*self) == rhs)

    def isExternal(self) -> "bool":
        return _external

    def heightForF(self, p) -> "float":
        return _heightAtOrigin
        + _heightForX * p.getX()
        + _heightForY * p.getY()
    def heightForF(self, p) -> "float":
        return
        _heightAtOrigin
        + _heightForX * p.x
        + _heightForY * p.y
    def heightForF(self, x, y) -> "float":
        return
        _heightAtOrigin
        + _heightForX * x
        + _heightForY * y

    def getNormal(self, x, y, z) -> None: ...

    def externalFace(self) -> "cF3D":
        result: "cF3D" = None
        result._external = True
        return result

class cF3D_FaceTracked(cF3D):
    # public:  (we are all consenting adults here)

    self._originalIndex: "tSigned32" = None

    def __init__(self):
        _originalIndex = -1
    def __init__(self, rhs):
        #        static_cast<cF3D>(*this) = rhs;         //...  why doesnt this work as expected?
        cF3D.copyFrom(rhs)
        _originalIndex = -1

    self.operator = =(const cF3D_FaceTracked rhs) const
        return _originalIndex == rhs._originalIndex and cF3D.operator==(rhs)
    bool operator!=(const cF3D_FaceTracked rhs) const
        return not ((*self) == rhs)

def GetVertexPoint(e) -> "tPoint":
    return e.vertex().getPoint()
def GetVertexPoint3(e) -> "tPoint3":
    return tPoint3(e.vertex()._x, e.vertex()._y, tSigned32(e._z), WORLD_RANGE)
def GetVertexPoint3F(e) -> "cVector3F":
    return cVector3F( float(e.vertex()._x), float(e.vertex()._y), e._z )
def GetVertexPoint(v) -> "tPoint":
    return v.getPoint()
def GetEdgeLine(e) -> "tLine":
    return tLine(GetVertexPoint(e),GetVertexPoint(e.next()))
def GetEdgeAxis(e) -> "tPoint":
    return GetVertexPoint(e.next())-GetVertexPoint(e)
def GetEdgeAxis3(e) -> "tPoint3":
    return GetVertexPoint3(e.next())-GetVertexPoint3(e)

def GetVertexPoint(e) -> "tPoint":
    return e.vertex().getPoint()
def GetVertexPoint(v) -> "tPoint":
    return v.getPoint()
def GetEdgeLine(e) -> "tLine":
    return tLine(GetVertexPoint(e),GetVertexPoint(e.next()))
def GetEdgeAxis(e) -> "tPoint":
    return GetVertexPoint(e.next())-GetVertexPoint(e)


# #endif // TMESH_INCLUDED
