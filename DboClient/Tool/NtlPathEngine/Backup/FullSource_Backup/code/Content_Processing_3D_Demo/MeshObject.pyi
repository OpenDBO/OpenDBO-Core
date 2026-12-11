# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/MeshObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/MeshObject.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef CONTENT_PROCESSING_3D_DEMO__MESH_OBJECT_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__MESH_OBJECT_INCLUDED = True

from SceneObject import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
cMeshRenderInfo = object  # forward declaration (python: "what is a forward declaration")

class cMeshObject(bSceneObject):
    self._base: "iFaceVertexMesh" = None

    self._cachedInstance: "iFaceVertexMesh" = None
    self._cachedRenderInfo: "cMeshRenderInfo" = None

    def invalidateCachedData(self) -> None: ...
    def generateCachedDataIfNotValid(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, attributes): ...
    def __del__(self): ...

    def renderEdges(self) -> None: ...
    def renderFaces(self) -> None: ...
    def getCachedInstance(self) -> "iFaceVertexMesh": ...
    def addAllPoints(self, addTo) -> None: ...

# #endif
