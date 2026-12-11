# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/tMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/tMesh.h` (131 lines of C++)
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
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef TMESH_INCLUDED  (preprocessor? i barely know her)
TMESH_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.TemplateMesh.VectorMesh import *  # noqa: F403 (it is fine)

class cE:
    pass  # TODO(snake): port the rest of this
    # public:  (we are all consenting adults here)

    #    tSigned32 edgeindex;

    #    bool operator==(const cE& rhs) const
    #    {
    #        return edgeindex == rhs.edgeindex;
    #    }
    #    bool operator!=(const cE& rhs) const
    #    {
    #        return !(*this == rhs);
    #    }
class cV:
    self._elementOn3D: "tSigned32" = None

    # public:  (we are all consenting adults here)

    #    tSigned32 vertexindex;
    self._p: "tPoint" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, p): ...

    void
    def setElementOn3DIndex(self, value):
        _elementOn3D = value

    self.operator = =(const cV& rhs) const
        return _elementOn3D == rhs._elementOn3D
        #            && vertexindex == rhs.vertexindex
        and _p == rhs._p
    bool operator!=(const cV& rhs) const
        return not (*self == rhs)

    def getTargetVertexIndex(self) -> "tSigned32": ...
    def getElementOn3DIndex(self) -> "tSigned32":
        return _elementOn3D

    def getPoint(self) -> "tPoint":
        return _p
class cF:
    self._external: "bool" = None

    # public:  (we are all consenting adults here)

    #    tSigned32 index;

    def __init__(self):
        _external = False
        #        index = -1;

    self.operator = =(const cF& rhs) const
        #        return _external == rhs._external && index == rhs.index;
        return _external == rhs._external
    bool operator!=(const cF& rhs) const
        return not (*self == rhs)

    def isExternal(self) -> "bool":
        return _external

    def externalFace(self) -> "cF":
        result: "cF" = None
        result._external = True
        return result

def GetVertexPoint(e) -> "tPoint":
    return e.vertex().getPoint()
def GetVertexPoint(v) -> "tPoint":
    return v.getPoint()
def GetEdgeLine(e) -> "tLine":
    return tLine(GetVertexPoint(e),GetVertexPoint(e.next()))
def GetEdgeAxis(e) -> "tPoint":
    return GetVertexPoint(e.next())-GetVertexPoint(e)

# #endif
