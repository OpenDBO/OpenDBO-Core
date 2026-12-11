# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaMeshWrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaMeshWrapper.h` (58 lines of C++)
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

# #ifndef MAYA_MESH_WRAPPER_INCLUDED  (preprocessor? i barely know her)
MAYA_MESH_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

MFnMesh = object  # forward declaration (python: "what is a forward declaration")
MDagPath = object  # forward declaration (python: "what is a forward declaration")
MColorArray = object  # forward declaration (python: "what is a forward declaration")
MFnDependencyNode = object  # forward declaration (python: "what is a forward declaration")
MObjectArray = object  # forward declaration (python: "what is a forward declaration")
MIntArray = object  # forward declaration (python: "what is a forward declaration")

class cMayaMeshWrapper(iFaceVertexMesh):
    self._mesh: "MFnMesh" = None
    self._transformedVertexXY: "list" = None
    self._transformedVertexZ: "list" = None
    self._surfaceTypes: "list" = None
    self._sectionIDs: "list" = None
    self._markerTypes: "list" = None

    def extractAttributesFromVertexColours(self, arg1) -> None: ...
    def extractAttributesFromMaterial(self, material, faceIndex) -> None: ...
    def extractAttributesFromShaders(self, shaders, indices) -> None: ...

    # public:  (we are all consenting adults here)

    def checkCanConstructFrom(self, dagPath) -> "bool": ...

    def __init__(self, dagPath, scale): ...
    def __del__(self): ...

    # iFaceVertexMesh interface

    def faces(self) -> "tSigned32": ...
    def vertices(self) -> "tSigned32": ...

    def vertexIndex(self, face, vertexInFace) -> "tSigned32": ...
    def vertexX(self, vertex) -> "tSigned32": ...
    def vertexY(self, vertex) -> "tSigned32": ...
    def vertexZ(self, vertex) -> "float": ...
    def surfaceType(self, face) -> "tSigned32": ...
    def faceAttribute(self, face, attributeIndex) -> "tSigned32": ...

# #endif
