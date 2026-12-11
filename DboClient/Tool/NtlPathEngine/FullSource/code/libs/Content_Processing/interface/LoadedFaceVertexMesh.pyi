# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/LoadedFaceVertexMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/interface/LoadedFaceVertexMesh.h` (68 lines of C++)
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
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef LOADED_FACE_VERTEX_MESH_INCLUDED  (preprocessor? i barely know her)
LOADED_FACE_VERTEX_MESH_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cLoadedFaceVertexMesh(iXMLHandler, iFaceVertexMesh):
    self._vertexXYs: "list" = None
    self._vertexZs: "list" = None
    self._faceVerts: "list" = None
    self._faceAttributes: "list" = None

    # public:  (we are all consenting adults here)

    # direct construction

    def addVertex(self, x, y, z) -> "tSigned32": ...
    def addFace(self, v0, v1, v2) -> "tSigned32": ...
    def setAttribute(self, face, atttribute, value) -> None: ...

    # iXMLHandler

    def element(self, el, attr) -> "iXMLHandler": ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32":
        return SizeL(_faceVerts) / 3
    def vertices(self) -> "tSigned32":
        return SizeL(_vertexZs)
    def vertexIndex(self, face, vertexInFace) -> "tSigned32":
        return _faceVerts[face * 3 + vertexInFace]
    def vertexX(self, vertex) -> "tSigned32":
        return _vertexXYs[vertex * 2 + 0]
    def vertexY(self, vertex) -> "tSigned32":
        return _vertexXYs[vertex * 2 + 1]
    def vertexZ(self, vertex) -> "float":
        return _vertexZs[vertex]
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...

# #endif
