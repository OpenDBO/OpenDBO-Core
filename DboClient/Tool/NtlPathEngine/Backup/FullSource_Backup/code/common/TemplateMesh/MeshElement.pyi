# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/MeshElement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/MeshElement.h` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MESH_ELEMENT_INCLUDED  (preprocessor? i barely know her)
MESH_ELEMENT_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)

class bMeshElement:
    # public:  (we are all consenting adults here)

    class eType(IntEnum):
        FACE = auto()
        EDGE = auto()
        VERTEX = auto()
        UNSET = auto()  # for internal use only

# template <class T>  (duck typing has entered the chat)
class cMeshElement(bMeshElement):
    # public:  (we are all consenting adults here)

    tThis = cMeshElement<T>
    tMesh = T
    tEdge = typename T.edge
    tVertex = typename T.vertex
    tFace = typename T.face

    # private:  (we are all consenting adults here)

    union
        _edge: "tEdge" = None
        _vertex: "tVertex" = None
        _face: "tFace" = None
    self._type: "eType" = None

    # public:  (we are all consenting adults here)

    # allow construction uninitialised
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # straightforward construct as element
    def __init__(self, face):
        _it._face = face
        _type = FACE
    def __init__(self, edge):
        _it._edge = edge
        _type = EDGE
    def __init__(self, vertex):
        _it._vertex = vertex
        _type = VERTEX

    def setInvalid(self) -> None:
        _type = UNSET
    def clear(self) -> None:
        _type = UNSET
    def valid(self) -> "bool":
        return _type != UNSET

    def type(self) -> "eType":
        assertD(_type != UNSET)
        return _type

    self.operator = =(const cMeshElement<T> rhs) const
        if type() != rhs.type():
            return False
        match type():
            case _:
                invalid()
            case UNSET:
                return True
            case FACE:
                return _it._face == rhs._it._face
            case EDGE:
                return _it._edge == rhs._it._edge
            case VERTEX:
                return _it._vertex == rhs._it._vertex
    bool operator!=(const cMeshElement<T> rhs) const
        return not (*self==rhs)

    def isVertex(self) -> "bool":
        return _type == VERTEX
    def isEdge(self) -> "bool":
        return _type == EDGE
    def isFace(self) -> "bool":
        return _type == FACE

    def isExternalVertex(self) -> "bool":
        return type() == VERTEX and VertexIsExternal(tMesh.firstEdge(_it._vertex))
    def isExternalEdge(self) -> "bool":
        return type() == EDGE and (_it._edge.face().isExternal() or _it._edge.twin().face().isExternal())
    def isExternalFace(self) -> "bool":
        return type() == FACE and _it._face.isExternal()


    def asFace(self) -> "tFace":
        assertD(_type == FACE)
        return _it._face
    def asEdge(self) -> "tEdge":
        assertD(_type == EDGE)
        return _it._edge
    def asVertex(self) -> "tVertex":
        assertD(_type == VERTEX)
        return _it._vertex

    def asEdgeInFace(self, f) -> "tEdge":
        assertD(_type == EDGE)
        if _it._edge.face() == f:
            return _it._edge
        assertD(_it._edge.twin().face() == f)
        return _it._edge.twin()
    def asEdgeFromVertex(self, v) -> "tEdge":
        assertD(_type == EDGE)
        if _it._edge.vertex() == v:
            return _it._edge
        assertD(_it._edge.twin().vertex() == v)
        return _it._edge.twin()
    def asEdgeFromVertex(self, v) -> "tEdge":
        return asEdgeFromVertex(v.asVertex())

    def getOverlappingFace(self) -> "tFace":
        match type():
            case _:
                invalid()
            case FACE:
                return _it._face
            case EDGE:
                if _it._edge.face().isExternal():
                    return _it._edge.twin().face()
            return _it._edge.face()
            case VERTEX:
                e = tMesh.firstEdge(_it._vertex)
            if e.face().isExternal():
                return e.twin().face()
            return e.face()

    def isPositionallyEquivalent(self, rhs) -> "bool":
        if type() != rhs.type():
            return False
        match type():
            case _:
                invalid()
            case FACE:
                return _it._face == rhs._it._face
            case EDGE:
                return _it._edge == rhs._it._edge or (_it._edge.twin().valid() and _it._edge.twin() == rhs._it._edge)
            case VERTEX:
                return _it._vertex == rhs._it._vertex


# #endif
