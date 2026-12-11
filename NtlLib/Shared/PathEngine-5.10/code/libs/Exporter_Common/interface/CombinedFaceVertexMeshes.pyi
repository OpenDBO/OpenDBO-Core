# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/interface/CombinedFaceVertexMeshes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/interface/CombinedFaceVertexMeshes.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from common.STL.vector import *  # noqa: F403 (it is fine)

class cCombinedFaceVertexMeshes(iFaceVertexMesh):
    const list& _baseMeshes
    self._baseMeshForFace: "list" = None
    self._baseMeshForVertex: "list" = None
    self._startFace: "list" = None
    self._startVertex: "list" = None

    # public:  (we are all consenting adults here)

    # base meshes and vector passed in here must remain valid (and unmodified) for the lifetime of this object
    def __init__(self, baseMeshes): ...

    def getOriginalMeshAndIndexForFace(self, face, originalMesh, originalIndex) -> None:
        originalMesh = _baseMeshForFace[face]
        originalIndex = face - _startFace[originalMesh]
    def getOriginalMeshAndIndexForVertex(self, vertex, originalMesh, originalIndex) -> None:
        originalMesh = _baseMeshForVertex[vertex]
        originalIndex = vertex - _startVertex[originalMesh]

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32":
        return SizeL(_baseMeshForFace)
    def vertices(self) -> "tSigned32":
        return SizeL(_baseMeshForVertex)
    def vertexIndex(self, face, vertexInFace) -> "tSigned32":
        baseMesh = _baseMeshForFace[face]
        baseFace = face - _startFace[baseMesh]
        return _baseMeshes[baseMesh].vertexIndex(baseFace, vertexInFace) + _startVertex[baseMesh]
    def vertexX(self, vertex) -> "tSigned32":
        baseMesh = _baseMeshForVertex[vertex]
        baseVertex = vertex - _startVertex[baseMesh]
        return _baseMeshes[baseMesh].vertexX(baseVertex)
    def vertexY(self, vertex) -> "tSigned32":
        baseMesh = _baseMeshForVertex[vertex]
        baseVertex = vertex - _startVertex[baseMesh]
        return _baseMeshes[baseMesh].vertexY(baseVertex)
    def vertexZ(self, vertex) -> "float":
        baseMesh = _baseMeshForVertex[vertex]
        baseVertex = vertex - _startVertex[baseMesh]
        return _baseMeshes[baseMesh].vertexZ(baseVertex)
    def faceAttribute(self, face, attributeIndex) -> "tSigned32":
        baseMesh = _baseMeshForFace[face]
        baseFace = face - _startFace[baseMesh]
        return _baseMeshes[baseMesh].faceAttribute(baseFace, attributeIndex)

# #endif
