# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/BridgingModifier.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/BridgingModifier.h` (232 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef EXPORTER_COMMON__COMBINED_FACE_VERTEX_MESHES_INCLUDED  (preprocessor? i barely know her)
EXPORTER_COMMON__COMBINED_FACE_VERTEX_MESHES_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cBridgingModifier(iFaceVertexMesh):
    self._base: "iFaceVertexMesh" = None
    self._baseVerts: "list" = None
    self._baseFaces: "list" = None
    self._extendedVertHorizontalCoords: "list" = None
    self._extendedVertZs: "list" = None

    def numberOfConnections(self) -> "tSigned32":
        return SizeL(_baseFaces)

    tSigned32
    def extendedVertexX(self, vertex):
        connection = vertex / 6
        match vertex % 6:
            case _:
                invalid()
            case 0:
                case 2:
                    return _base.vertexX(_baseVerts[connection * 2])
            case 1:
                return _base.vertexX(_baseVerts[connection * 2 + 1])
            case 3:
                case 5:
                    return _extendedVertHorizontalCoords[connection * 4]
            case 4:
                return _extendedVertHorizontalCoords[connection * 4 + 2]
    tSigned32
    def extendedVertexY(self, vertex):
        connection = vertex / 6
        match vertex % 6:
            case _:
                invalid()
            case 0:
                case 2:
                    return _base.vertexY(_baseVerts[connection * 2])
            case 1:
                return _base.vertexY(_baseVerts[connection * 2 + 1])
            case 3:
                case 5:
                    return _extendedVertHorizontalCoords[connection * 4 + 1]
            case 4:
                return _extendedVertHorizontalCoords[connection * 4 + 3]

    def connectionIsOn(self, i) -> "bool":
        return extendedVertexX(i * 6 + 0) != extendedVertexX(i * 6 + 3)
        or extendedVertexY(i * 6 + 0) != extendedVertexY(i * 6 + 3)
        or extendedVertexX(i * 6 + 1) != extendedVertexX(i * 6 + 4)
        or extendedVertexY(i * 6 + 1) != extendedVertexY(i * 6 + 4)

    # public:  (we are all consenting adults here)

    # base mesh must remain valid (and unmodified) for the lifetime of this object
    def __init__(self, base, connectingEdgeInfo): ...

    def setConnectionTarget(self, i, startX, startY, startZ, endX, endY, endZ) -> None: ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32":
        return _base.faces() + numberOfConnections() * 4
    def vertices(self) -> "tSigned32":
        return _base.vertices() + numberOfConnections() * 6
    def vertexIndex(self, face, vertexInFace) -> "tSigned32":
        if face < _base.faces():
            return _base.vertexIndex(face, vertexInFace)
        face -= _base.faces()
        connection = face / 4
        face &= 3
        startV = _base.vertices() + connection * 6
        match face:
            case _:
                invalid()
            case 0:
                match vertexInFace:
                    case _:
                        invalid()
                    case 0:
                        return startV + 0
                    case 1:
                        return startV + 3
                    case 2:
                        return startV + 1
            case 1:
                match vertexInFace:
                    case _:
                        invalid()
                    case 0:
                        return startV + 1
                    case 1:
                        return startV + 3
                    case 2:
                        return startV + 4
            case 2:
                match vertexInFace:
                    case _:
                        invalid()
                    case 0:
                        return startV + 0
                    case 1:
                        return startV + 2
                    case 2:
                        return startV + 1
            case 3:
                match vertexInFace:
                    case _:
                        invalid()
                    case 0:
                        return startV + 3
                    case 1:
                        return startV + 4
                    case 2:
                        return startV + 5
    def vertexX(self, vertex) -> "tSigned32":
        if vertex < _base.vertices():
            return _base.vertexX(vertex)
        return extendedVertexX(vertex - _base.vertices())
    def vertexY(self, vertex) -> "tSigned32":
        if vertex < _base.vertices():
            return _base.vertexY(vertex)
        return extendedVertexY(vertex - _base.vertices())
    def vertexZ(self, vertex) -> "float":
        if vertex < _base.vertices():
            return _base.vertexZ(vertex)
        vertex -= _base.vertices()
        connection = vertex / 6
        match vertex % 6:
            case _:
                invalid()
            case 0:
                return _base.vertexZ(_baseVerts[connection * 2])
            case 1:
                return _base.vertexZ(_baseVerts[connection * 2 + 1])
            case 2:
                return _base.vertexZ(_baseVerts[connection * 2]) + 10.
            case 3:
                return _extendedVertZs[connection * 2]
            case 4:
                return _extendedVertZs[connection * 2 + 1]
            case 5:
                return _extendedVertZs[connection * 2] + 10.
    def faceAttribute(self, face, attributeIndex) -> "tSigned32":
        if face < _base.faces():
            return _base.faceAttribute(face, attributeIndex)
        face -= _base.faces()
        connection = face / 4
        face = (face & 3)
        if face < 2:
            # bridging geometry
            return _base.faceAttribute(_baseFaces[connection], attributeIndex)
        # connecting edge markers
        if attributeIndex == PE_FaceAttribute_MarksConnectingEdge:
            if connectionIsOn(connection):
                return 1
            return 0
        return -1

# #endif
