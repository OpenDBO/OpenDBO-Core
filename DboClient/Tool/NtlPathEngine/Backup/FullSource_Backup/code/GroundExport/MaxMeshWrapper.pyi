# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MaxMeshWrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MaxMeshWrapper.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef MAX_MESH_WRAPPER_INCLUDED  (preprocessor? i barely know her)
MAX_MESH_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
Mesh = object  # forward declaration (python: "what is a forward declaration")
Matrix3 = object  # forward declaration (python: "what is a forward declaration")

class cMaxMeshWrapper(iFaceVertexMesh):
    self._mesh: "Mesh" = None
    self._transformedVertexXY: "list" = None
    self._transformedVertexZ: "list" = None
    self._surfaceTypes: "list" = None
    self._sectionIDs: "list" = None
    self._markerTypes: "list" = None
    self._negateY: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, mesh, matrix, useMaterialIDs, setTerrainLayer, externalShapeAndPortalMarkers, scale, negateY): ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32": ...
    def vertices(self) -> "tSigned32": ...
    def vertexIndex(self, face, vertexInFace) -> "tSigned32": ...
    def vertexX(self, vertex) -> "tSigned32": ...
    def vertexY(self, vertex) -> "tSigned32": ...
    def vertexZ(self, vertex) -> "float": ...
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...

# #endif
